"""Filter rollout fields from the exported GraphQL request examples."""

import json
from pathlib import Path

from graphql import Visitor, parse, visit
from graphql.language import FieldNode, InlineFragmentNode, OperationType


def rollout_fields_from_sdl(sdl, introspection):
    """Get applied directives for output fields in the introspection snapshot."""
    fields_by_type = {
        item["name"]: {field["name"] for field in item.get("fields") or ()}
        for item in introspection["data"]["__schema"]["types"]
    }
    rollout_fields = {}
    for definition in parse(sdl).definitions:
        if definition.kind not in {
            "object_type_definition", "object_type_extension",
            "interface_type_definition", "interface_type_extension",
        }:
            continue
        name = definition.name.value
        for field in definition.fields or ():
            if (field.name.value in fields_by_type.get(name, ())
                    and any(directive.name.value == "rollout" for directive in field.directives or ())):
                rollout_fields.setdefault(name, set()).add(field.name.value)
    return {name: sorted(fields) for name, fields in rollout_fields.items()}


def named_type(type_ref):
    while type_ref.get("ofType") is not None:
        type_ref = type_ref["ofType"]
    return type_ref["name"]


def apply_selection_edits(query, edits):
    """Edit the original source so retained selections keep their formatting."""
    for start, end, replacement in sorted(edits, reverse=True):
        if not replacement:
            line_start = query.rfind("\n", 0, start) + 1
            line_end = query.find("\n", end)
            if (line_end != -1 and not query[line_start:start].strip()
                    and not query[end:line_end].strip()):
                start, end = line_start, line_end + 1
        query = query[:start] + replacement + query[end:]
    return query


class UsedVariables(Visitor):
    def __init__(self):
        super().__init__()
        self.names = set()

    def enter_variable_definition(self, *_):
        return self.SKIP

    def enter_variable(self, node, *_):
        self.names.add(node.name.value)


class RolloutFilter:
    def __init__(self, introspection, rollout_fields):
        schema = introspection["data"]["__schema"]
        self.rollout_fields = rollout_fields
        self.roots = {
            operation: schema[key]["name"]
            for operation, key in (
                (OperationType.QUERY, "queryType"),
                (OperationType.MUTATION, "mutationType"),
            )
            if schema.get(key)
        }
        self.output_types = {
            item["name"]: {field["name"]: named_type(field["type"]) for field in item["fields"]}
            for item in schema["types"] if item.get("fields")
        }

    def keep_selection(self, node, parent_type, operation_path, edits):
        on_operation_path = False
        if isinstance(node, FieldNode):
            name = node.name.value
            on_operation_path = bool(operation_path and name == operation_path[0])
            if not on_operation_path and name in self.rollout_fields.get(parent_type, ()):
                return False
            operation_path = operation_path[1:] if on_operation_path else ()
            if node.selection_set is None:
                return True
            parent_type = self.output_types[parent_type][name]
        elif isinstance(node, InlineFragmentNode) and node.type_condition:
            parent_type = node.type_condition.name.value

        # The generator uses inline fragments and emits one operation per document.
        children = node.selection_set.selections
        removed = [
            child for child in children if not self.keep_selection(child, parent_type, operation_path, edits)
        ]
        if len(removed) == len(children):
            if not on_operation_path:
                return False
            # Replace the first removed field in place to preserve the operation's indentation.
            first, *removed = removed
            edits.append((first.loc.start, first.loc.end, "__typename"))
        edits.extend((child.loc.start, child.loc.end, "") for child in removed)
        return True

    def payload(self, payload, operation_name):
        query = payload["query"]
        operation = parse(query).definitions[0]
        # The dotted filename identifies the namespace fields and the operation itself.
        operation_path = tuple(operation_name.split(".")[1:])
        edits = []
        if not self.keep_selection(operation, self.roots[operation.operation], operation_path, edits):
            raise ValueError(f"No selections remain in {operation_name}")
        if not edits:
            return payload

        query = apply_selection_edits(query, edits)
        operation = parse(query).definitions[0]
        definitions = operation.variable_definitions or ()
        used = UsedVariables()
        visit(operation, used)
        variables = payload["variables"].copy()
        kept = []
        for definition in definitions:
            name = definition.variable.name.value
            if name in used.names:
                kept.append(query[definition.loc.start:definition.loc.end])
            else:
                variables.pop(name, None)

        if len(kept) != len(definitions):
            first, last = definitions[0].loc, definitions[-1].loc
            if kept:
                query = query[:first.start] + " ".join(kept) + query[last.end:]
            else:
                opening, closing = first.start_token.prev, last.end_token.next
                query = query[:opening.start].rstrip(" \t") + query[closing.end:]

        return {**payload, "query": query, "variables": variables}


def filter_exports(introspection, rollout_fields):
    rollout_filter = RolloutFilter(introspection, rollout_fields)
    for json_path in sorted(Path("../queryPayloads").glob("*.json")):
        payload = json.loads(json_path.read_text(encoding="utf-8"))
        filtered = rollout_filter.payload(payload, json_path.stem)
        if filtered != payload:
            json_path.write_text(json.dumps(filtered, indent=4, sort_keys=True), encoding="utf-8")
            if filtered["query"] != payload["query"]:
                json_path.with_suffix(".txt").write_text(filtered["query"], encoding="utf-8")

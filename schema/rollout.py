"""Filter rollout fields from the exported GraphQL request examples."""

import json
from pathlib import Path

from graphql import Visitor, parse, print_ast, visit
from graphql.language import FieldNode, InlineFragmentNode, OperationType


def rollout_fields_from_sdl(sdl, introspection):
    """Get applied directives for fields present in the introspection snapshot."""
    fields_by_type = {
        item["name"]: {field["name"] for field in
                       (item.get("fields") or item.get("inputFields") or ())}
        for item in introspection["data"]["__schema"]["types"]
    }
    rollout_fields = {}
    for definition in parse(sdl).definitions:
        if definition.kind not in {
            "object_type_definition", "object_type_extension",
            "interface_type_definition", "interface_type_extension",
            "input_object_type_definition", "input_object_type_extension",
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


def replace_node(node, **changes):
    return type(node)(**{key: changes.get(key, getattr(node, key)) for key in node.keys})


class UsedVariables(Visitor):
    def __init__(self):
        super().__init__()
        self.names = set()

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
        self.input_fields = {
            item["name"]: {field["name"]: field for field in item["inputFields"]}
            for item in schema["types"] if item.get("inputFields")
        }

    def selection(self, node, parent_type, namespace_path):
        if isinstance(node, FieldNode):
            name = node.name.value
            is_namespace = bool(namespace_path and name == namespace_path[0])
            if not is_namespace and name in self.rollout_fields.get(parent_type, ()):
                return None
            namespace_path = namespace_path[1:] if is_namespace else ()
            if node.selection_set is None:
                return node
            parent_type = self.output_types[parent_type][name]
        elif isinstance(node, InlineFragmentNode) and node.type_condition:
            parent_type = node.type_condition.name.value

        # The generator uses inline fragments and emits one operation per document.
        selections = []
        for child in node.selection_set.selections:
            retained = self.selection(child, parent_type, namespace_path)
            if retained is not None:
                selections.append(retained)
        if not selections:
            return None
        selections = tuple(selections)
        if selections == node.selection_set.selections:
            return node
        selection_set = replace_node(node.selection_set, selections=selections)
        return replace_node(node, selection_set=selection_set)

    def input_value(self, value, type_name):
        if isinstance(value, list):
            return [self.input_value(item, type_name) for item in value]
        if not isinstance(value, dict) or type_name not in self.input_fields:
            return value
        fields = self.input_fields[type_name]
        result = {}
        for name, item in value.items():
            field = fields[name]
            required = field["type"]["kind"] == "NON_NULL" and field["defaultValue"] is None
            if required or name not in self.rollout_fields.get(type_name, ()):
                result[name] = self.input_value(item, named_type(field["type"]))
        return result

    def payload(self, payload, operation_name):
        document = parse(payload["query"])
        original = document.definitions[0]
        # Only the parent fields in the dotted operation path are namespaces.
        namespace_path = operation_name.split(".")[1:-1]
        operation = self.selection(original, self.roots[original.operation], namespace_path)
        if operation is None:
            return None

        query = payload["query"]
        variables = payload["variables"].copy()
        if operation is not original:
            used = UsedVariables()
            visit(operation.selection_set, used)
            kept_definitions = []
            for definition in operation.variable_definitions or ():
                name = definition.variable.name.value
                if name in used.names:
                    kept_definitions.append(definition)
                else:
                    variables.pop(name, None)
            operation = replace_node(operation, variable_definitions=tuple(kept_definitions))
            query = print_ast(operation)

        for definition in operation.variable_definitions or ():
            name = definition.variable.name.value
            if name in variables:
                type_node = definition.type
                while type_node.kind != "named_type":
                    type_node = type_node.type
                variables[name] = self.input_value(variables[name], type_node.name.value)

        return {**payload, "query": query, "variables": variables}


def filter_exports(introspection, rollout_fields):
    rollout_filter = RolloutFilter(introspection, rollout_fields)
    for json_path in sorted(Path("../queryPayloads").glob("*.json")):
        payload = json.loads(json_path.read_text(encoding="utf-8"))
        filtered = rollout_filter.payload(payload, json_path.stem)
        if filtered is None:
            json_path.unlink()
            json_path.with_suffix(".txt").unlink()
        elif filtered != payload:
            json_path.write_text(json.dumps(filtered, indent=4, sort_keys=True), encoding="utf-8")
            if filtered["query"] != payload["query"]:
                json_path.with_suffix(".txt").write_text(filtered["query"], encoding="utf-8")

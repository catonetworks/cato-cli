import json
import sys
import unittest
from pathlib import Path

from graphql import build_schema, introspection_from_schema, parse, validate
from schema_utils import load_test_schema


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "schema"))
sys.path.insert(0, str(ROOT))

import catolib
from rollout import RolloutFilter, rollout_fields_from_sdl
from catocli.Utils.graphql_utils import generateGraphqlPayload, renderArgsAndFields


def load_introspection():
    with (ROOT / "schema/introspection.json").open(encoding="utf-8") as handle:
        types = json.load(handle)["data"]["__schema"]["types"]

    categories = {
        "OBJECT": "objects",
        "INTERFACE": "interfaces",
        "UNION": "unions",
        "INPUT_OBJECT": "input_objects",
        "ENUM": "enums",
        "SCALAR": "scalars",
    }
    for category in catolib.catoApiIntrospection.values():
        category.clear()
    for type_obj in types:
        category = categories.get(type_obj["kind"])
        if category:
            catolib.catoApiIntrospection[category][type_obj["name"]] = type_obj


def generated_query(operation_name):
    with (ROOT / "models" / f"{operation_name}.json").open(encoding="utf-8") as handle:
        operation = json.load(handle)
    variables = catolib.generateExampleVariables(operation)
    return generateGraphqlPayload(
        variables,
        operation,
        operation_name,
        renderArgsAndFields_func=lambda response, values, current, definition, name, indent, dynamic: renderArgsAndFields(
            response,
            values,
            current,
            definition,
            name,
            indent,
            dynamic,
            None,
        ),
    )["query"]


class GeneratedGraphQLPayloadTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        load_introspection()
        cls.schema = load_test_schema()

    def test_all_generated_operations_validate_against_introspection(self):
        failures = []
        payload_paths = sorted((ROOT / "queryPayloads").glob("*.txt"))

        self.assertTrue(payload_paths, "no generated GraphQL operations found")
        for payload_path in payload_paths:
            try:
                document = parse(payload_path.read_text(encoding="utf-8"))
            except Exception as error:
                failures.append(f"{payload_path.name}: {error}")
                continue

            failures.extend(
                f"{payload_path.name}: {error.message}"
                for error in validate(self.schema, document)
            )

        self.assertEqual([], failures, "\n" + "\n".join(failures))

    def test_rollout_selections_are_omitted_from_checked_in_exports(self):
        name = "query.site.siteGeneralDetails"
        document = (ROOT / "queryPayloads" / f"{name}.txt").read_text()
        body = json.loads((ROOT / "queryPayloads" / f"{name}.json").read_text())
        self.assertIn("siteBandwidthLimit", generated_query(name))
        self.assertNotIn("siteBandwidthLimit", document)
        self.assertIn("\t\t\tworkingHours {\n", document)
        self.assertEqual(document, body["query"])

        name = "mutation.site.updateSiteGeneralDetails"
        body = json.loads((ROOT / "queryPayloads" / f"{name}.json").read_text())
        self.assertIn("siteBandwidthLimit", body["variables"]["updateSiteGeneralDetailsInput"])

    def test_every_operation_has_both_export_files(self):
        operations = {path.stem for path in (ROOT / "models").glob("*.json")}
        self.assertTrue(operations)
        for suffix in ("json", "txt"):
            exports = {path.stem for path in (ROOT / "queryPayloads").glob(f"*.{suffix}")}
            self.assertEqual(operations, exports)

    def test_ztna_connector_exports_keep_the_rollout_namespace(self):
        for name in (
            "query.ztnaAppConnector.ztnaAppConnector",
            "mutation.ztnaAppConnector.addZtnaAppConnector",
        ):
            with self.subTest(operation=name):
                document = (ROOT / "queryPayloads" / f"{name}.txt").read_text()
                body = json.loads((ROOT / "queryPayloads" / f"{name}.json").read_text())
                self.assertIn("lanInterface", generated_query(name))
                self.assertEqual(document, body["query"])
                self.assertEqual(
                    "ztnaAppConnector",
                    parse(document).definitions[0].selection_set.selections[0].name.value,
                )
                self.assertNotIn("lanInterface", document)

    def test_rollout_filter_respects_parent_types_and_prunes_empty_selections(self):
        sdl = """
            directive @rollout on FIELD_DEFINITION | INPUT_FIELD_DEFINITION
            type Query { stable: Stable early: Early @rollout }
            type Mutation { update(input: Input!): Stable }
            type Stable { flag: Boolean variant: Variant nested: Nested @rollout }
            union Variant = Early | Other
            type Early { flag(filter: Int): Boolean nested: Nested @rollout }
            type Nested { get: Stable blocked: GatedPayload @rollout }
            type GatedPayload { gated(arg: Int): Boolean @rollout }
            extend type Early { available: Boolean @rollout }
            type Other { available: Boolean }
            input Input { keep: String early: String @rollout }
        """
        schema = build_schema(sdl)
        snapshot = {"data": introspection_from_schema(schema)}
        fields = rollout_fields_from_sdl(sdl, snapshot)
        rollout_filter = RolloutFilter(snapshot, fields)
        query = """
            query Test($filter: Int) {
              early { flag(filter: $filter) }
              stable {
                flag
                variant {
                  ... on Early { alias: available }
                  ... on Other { available }
                }
              }
            }
        """
        filtered = rollout_filter.payload({"query": query, "variables": {"filter": 1}}, "query.stable")
        self.assertEqual([], validate(schema, parse(filtered["query"])))
        self.assertNotIn("$filter", filtered["query"])
        self.assertNotIn("alias", filtered["query"])
        self.assertIn("... on Other", filtered["query"])
        self.assertEqual({}, filtered["variables"])
        payload = {"query": "{ early { flag } }", "variables": {}}
        self.assertEqual(payload, rollout_filter.payload(payload, "query.early"))

        removed_line = "\t\t\t\tnested { get { flag } }\n"
        nested = (
            "{\n\talias: early {\n\t\tnested {\n\t\t\tget {\n\t\t\t\tflag\n"
            + removed_line
            + "\t\t\t}\n\t\t}\n\t}\n}"
        )
        filtered = rollout_filter.payload({"query": nested, "variables": {}}, "query.early.nested.get")
        self.assertEqual(nested.replace(removed_line, ""), filtered["query"])
        self.assertEqual([], validate(schema, parse(filtered["query"])))
        gated = "query Test($arg: Int) { early { nested { blocked { gated(arg: $arg) } } } }"
        filtered = rollout_filter.payload({"query": gated, "variables": {"arg": 1}},
                                          "query.early.nested.blocked")
        expected = "query Test { early { nested { blocked { __typename } } } }"
        self.assertEqual(parse(expected, no_location=True), parse(filtered["query"], no_location=True))
        self.assertEqual([], validate(schema, parse(filtered["query"])))
        self.assertEqual({}, filtered["variables"])

        mutation = "mutation Update($input: Input!) { update(input: $input) { flag } }"
        payload = {"query": mutation, "variables": {"input": {"keep": "a", "early": "b"}}}
        self.assertEqual(payload, rollout_filter.payload(payload, "mutation.update"))
        self.assertNotIn("Input", fields)

    def test_policy_generation_retains_section_ownership(self):
        name = "query.policy.internetFirewall.policy"
        query = generated_query(name)
        self.assertEqual(2, query.count("subPolicyId"))
        self.assertEqual([], validate(self.schema, parse(query)))
        for suffix in ("json", "txt"):
            path = ROOT / "queryPayloads" / f"{name}.{suffix}"
            exported = json.loads(path.read_text())["query"] if suffix == "json" else path.read_text()
            self.assertEqual(2, exported.count("subPolicyId"))

    def test_copilot_keeps_supported_response_fields(self):
        query = generated_query("query.copilot")
        self.assertNotIn("getAccountAgentScope", query)
        self.assertIn("aiAgentMode", query)
        self.assertEqual([], validate(self.schema, parse(query)))

    def test_account_arguments_are_rendered(self):
        remove_account = generated_query("mutation.accountManagement.removeAccount")
        account_snapshot = generated_query("query.accountSnapshot")

        self.assertIn("removeAccount ( accountId:$accountIdToRemove", remove_account)
        self.assertIn("$accountId:ID!", remove_account)
        self.assertIn("$accountIdToRemove:ID!", remove_account)
        self.assertNotIn("accountSnapshot ( )", account_snapshot)
        self.assertIn("accountSnapshot {", account_snapshot)

    def test_user_operations_use_current_import_type(self):
        self.assertNotIn("importType", self.schema.get_type("User").fields)
        for operation_name in (
            "query.user.userList",
            "mutation.user.createUser",
            "mutation.user.updateUser",
            "mutation.user.enableUser",
            "mutation.user.disableUser",
        ):
            with self.subTest(operation=operation_name):
                query = generated_query(operation_name)
                self.assertNotRegex(query, r"\bimportType\b")
                self.assertIn("userImportType", query)
                self.assertEqual([], validate(self.schema, parse(query)))

    def test_union_is_rendered_once(self):
        query = generated_query("query.auditFeed")

        self.assertNotIn("\n\t\t\t\t\t{\n", query)
        self.assertEqual(query.count("... on StringValue"), 1)
        self.assertEqual(query.count("... on DateValue"), 1)
        self.assertEqual(query.count("... on Entity"), 1)

    def test_xdr_complex_fields_and_interface_conflicts(self):
        query = generated_query("query.xdr.stories")

        self.assertIn("... on MicrosoftEndpoint", query)
        self.assertIn("analystFeedback {\n", query)
        self.assertIn("site {\n", query)
        self.assertIn("device {\n", query)
        self.assertIn("alerts {\n", query)
        self.assertIn("statusCatoEndpoint: status", query)
        self.assertIn("statusMicrosoftEndpoint: status", query)
        self.assertEqual(query.count("siteName"), 1)
        self.assertNotIn("\n\t\t\t\t\tanalystFeedback\n", query)
        self.assertNotIn("\n\t\t\t\t\tdevice\n", query)
        self.assertNotIn("\n\t\t\t\t\talerts\n", query)
        self.assertNotRegex(query, r"\.\.\. on \w+ \{\n\s*\}")


if __name__ == "__main__":
    unittest.main()

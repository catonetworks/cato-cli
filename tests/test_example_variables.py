import datetime
import ipaddress
import json
import shlex
import subprocess
import sys
import unittest
from pathlib import Path
from zoneinfo import ZoneInfo

from graphql import parse
from graphql.execution.values import get_variable_values
from schema_utils import load_test_schema
from test_utils import load_test_settings, load_test_payloads_tests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "schema"))
import catolib


class ExampleVariablesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = load_test_schema()

    def test_generated_examples_match_schema_and_checked_in_payloads(self):
        paths = sorted((ROOT / "queryPayloads").glob("*.json"))
        self.assertTrue(paths)
        for path in paths:
            with self.subTest(operation=path.stem):
                payload = json.loads(path.read_text())
                model = json.loads((ROOT / "models" / path.name).read_text())
                variables = catolib.generateExampleVariables(model)
                definitions = parse(payload["query"]).definitions[0].variable_definitions or ()
                # Rollout-only selections can remove declarations from the exported document.
                declared = {definition.variable.name.value for definition in definitions}
                variables = {
                    name: value for name, value in variables.items()
                    if name in payload["variables"] or name in declared
                }
                self.assertEqual(payload["variables"], variables)
                # Account context is injected by the CLI profile.
                variables = {**payload["variables"], "accountID": "12345", "accountId": "12345"}
                # Operations without variables may expose None in graphql-core 3.3.
                result = get_variable_values(self.schema, definitions or (), variables)
                # graphql-core 3.3 wraps successful coercion in VariableValues;
                # 3.2 returns the dictionary directly. Errors remain a list.
                coerced = getattr(result, "coerced", result)
                self.assertIsInstance(coerced, dict, result)

    def test_refreshed_live_test_fixtures_match_schema(self):
        settings = load_test_settings()
        cases = load_test_payloads_tests(set(), settings["overrideOperationPayload"])
        for name in ("query.hardware", "query.networkConfig.connectionSla.siteSettings",
                     "query.site.socketAddOnCardList"):
            with self.subTest(operation=name):
                variables = {**cases[name]["payload"], "accountId": "12345"}
                payload = json.loads((ROOT / "queryPayloads" / f"{name}.json").read_text())
                definitions = parse(payload["query"]).definitions[0].variable_definitions or ()
                result = get_variable_values(self.schema, definitions, variables)
                self.assertIsInstance(getattr(result, "coerced", result), dict, result)
                if name != "query.hardware":
                    site = next(iter(cases[name]["payload"].values()))["site"]
                    self.assertEqual("ID", site["by"])
                    self.assertTrue(site["input"].isdigit(), site)

    def test_custom_scalar_formats(self):
        def example(name):
            return catolib.renderInputFieldVal({"type": {"name": name, "kind": ["SCALAR"]}})

        self.assertEqual(example("TimeFrame"), "last.P1D")
        # Python 3.10 needs an explicit offset for the ISO 8601 UTC suffix.
        datetime.datetime.fromisoformat(example("DateTime").replace("Z", "+00:00"))
        datetime.date.fromisoformat(example("Date"))
        datetime.time.fromisoformat(example("Time"))
        ZoneInfo(example("TimeZone"))
        ipaddress.ip_address(example("IPAddress"))
        ipaddress.ip_network(example("IPSubnet"))
        start, end = example("IPRange").split("-")
        self.assertLess(ipaddress.ip_address(start), ipaddress.ip_address(end))
        self.assertIsInstance(example("Map"), dict)
        for name in ("Port", "Vlan", "Long", "NetworkBandwidth", "ApplicationRisk"):
            self.assertIsInstance(example(name), int)
        self.assertRegex(example("SHA_256"), r"^[0-9a-f]{64}$")

    def test_missing_argument_example_is_shell_ready(self):
        result = subprocess.run(
            [sys.executable, "-m", "catocli", "query", "events"],
            cwd=ROOT, capture_output=True, text=True, timeout=30, check=True,
        )
        example = next(line.removeprefix("Example: ") for line in result.stdout.splitlines()
                       if line.startswith("Example: "))
        command = shlex.split(example)
        self.assertEqual(command[:3], ["catocli", "query", "events"])
        self.assertEqual(len(command), 4)
        variables = json.loads(command[3])
        self.assertEqual(variables["timeFrame"], "last.P1D")
        for name in ("eventsDimension", "eventsFilter", "eventsMeasure", "eventsPostAggFilter", "eventsSort"):
            self.assertIsInstance(variables[name], list)


if __name__ == "__main__":
    unittest.main()

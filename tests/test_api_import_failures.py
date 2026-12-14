"""Offline regression tests for API import failures."""
from argparse import Namespace
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from catocli.Utils import clidriver
from catocli.parsers.custom.import_to_api import engine, specs


@pytest.mark.parametrize("mode", ["upsert", "skip_if_exists"])
def test_failed_lookup_prevents_writes(mode):
    args = Namespace(json_file="unused.json", **{mode: True})
    with patch.object(engine, "load_json_array", return_value=[{"name": "example"}]), \
            patch.object(engine, "makeCall", side_effect=RuntimeError("lookup failed")) as api:
        result = engine.run(specs.TYPE_SPECS["fqdn_containers"], args, SimpleNamespace(accountID="test"))
    assert result[0]["success"] is False
    assert api.call_count == 1


def test_malformed_entry_allows_later_items():
    args = Namespace(json_file="unused.json", dry_run=True)
    with patch.object(engine, "load_json_array", return_value=[None, {"name": "example", "values": []}]):
        result = engine.run(specs.TYPE_SPECS["fqdn_containers"], args, SimpleNamespace(accountID="test"))[0]
    assert result["failed"] == 1
    assert result["created"] == 1
    assert result["success"] is False


def test_missing_import_file_returns_failure():
    with patch.object(clidriver, "get_configuration", return_value=SimpleNamespace(accountID="test")):
        assert clidriver.main(["import", "fqdn_containers", "/nonexistent-review-input.json", "--dry-run"]) == 1


def test_stdout_export_failure_returns_failure():
    with patch.object(clidriver, "get_configuration", return_value=SimpleNamespace(accountID="test")), \
            patch("catocli.parsers.custom.export_rules.export_rules.makeCall", side_effect=ValueError("API failed")):
        assert clidriver.main(["export", "sb_rules", "--stdout"]) == 1

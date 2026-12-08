"""Offline regression coverage for --no-account-suffix on every export type."""

import argparse
import json
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import pytest

from catocli.parsers.custom.customLib import writeDataToFile
from catocli.parsers.custom.export_deps import export_deps
from catocli.parsers.custom.export_rules import export_rules, export_rules_parse
from catocli.parsers.custom.export_sites import export_sites
from catocli.parsers.utils.export_utils import generate_export_filename


@pytest.fixture
def parser():
    root = argparse.ArgumentParser(prog="catocli")
    export_rules_parse(root.add_subparsers())
    return root


def test_every_export_command_accepts_flag_and_defaults_to_false(parser):
    registry = parser.parse_args(["export", "all"])._export_subparsers
    for name in registry.choices:
        assert not parser.parse_args(["export", name]).no_account_suffix, name
        assert parser.parse_args(["export", name, "--no-account-suffix"]).no_account_suffix, name
        assert "--no-account-suffix" in registry.choices[name].format_help(), name


RULE_FAMILIES = [
    ("if_rules", "internetFirewall"),
    ("wf_rules", "wanFirewall"),
    ("pa_rules", "privateAccess"),
    ("apc_rules", "applicationControl"),
    ("atr_rules", "appTenantRestriction"),
    ("ts_rules", "terminalServer"),
    ("amfh_rules", "antiMalwareFileHash"),
    ("ssia_rules", "sdpStaticIpAllocation"),
    ("dia_rules", "dynamicIpAllocation"),
    ("cc_rules", "clientConnectivity"),
    ("st_rules", "splitTunnel"),
    ("rpf_rules", "remotePortFwd"),
    ("swp_rules", "siteWebProxy"),
    ("sb_rules", "socketBypass"),
    ("ao_rules", "ztnaAlwaysOn"),
    ("lan_fw_rules", "socketLan"),
    ("tls_rules", "tlsInspect"),
    ("wnw_rules", "wanNetwork"),
]


@pytest.mark.parametrize("export_type,policy_key", RULE_FAMILIES)
@pytest.mark.parametrize("no_suffix", [False, True])
@pytest.mark.parametrize("timestamped", [False, True])
def test_rule_filenames(parser, tmp_path, export_type, policy_key, no_suffix, timestamped):
    argv = ["export", export_type, "-accountID", "15412", "--output-directory", str(tmp_path)]
    if no_suffix:
        argv.append("--no-account-suffix")
    if timestamped:
        argv.append("--append-timestamp")
    args = parser.parse_args(argv)
    response = {"data": {"policy": {policy_key: {"policy": {
        "enabled": True, "rules": [], "sections": [], "revision": {},
    }}}}}
    with patch.object(export_rules, "makeCall", return_value=response) as api:
        result = args.func(args, None)[0]
    assert result["success"], result
    api.assert_called_once()
    path = Path(result["output_file"])
    assert path.is_file()
    assert ("_15412" in path.stem) is not no_suffix
    if timestamped:
        assert len(path.stem.rsplit("_", 2)[-2]) == 10  # YYYY-MM-DD
    assert json.loads(path.read_text())["data"]["policy"]


def test_reported_sb_command_filters_predefined_and_omits_suffix(parser, tmp_path):
    args = parser.parse_args([
        "export", "sb_rules", "--no-account-suffix", "--output-directory", str(tmp_path),
        "--exclude-predefined", "-accountID", "15412",
    ])
    response = {"data": {"policy": {"socketBypass": {"policy": {
        "rules": [{"rule": {"name": "Predefined Bypass"}, "properties": []}],
        "sections": [], "enabled": True, "revision": {},
    }}}}}
    with patch.object(export_rules, "makeCall", return_value=response):
        result = args.func(args, None)[0]
    assert result["success"], result
    assert Path(result["output_file"]).name == "all_sb_rules_and_sections.json"
    assert json.loads(Path(result["output_file"]).read_text())["data"]["policy"]["socketBypass"]["policy"]["rules"] == []


@pytest.mark.parametrize("export_type", [
    "socket_sites", "vsocket_sites", "ipsec_sites", "interconnect_sites",
])
def test_site_json_filenames(parser, tmp_path, export_type):
    args = parser.parse_args([
        "export", export_type, "--no-account-suffix", "--output-directory", str(tmp_path),
        "-accountID", "15412",
    ])
    # Enumerate one site outside every bucket to exercise the writer without
    # requiring unrelated site/interface configuration.
    with patch.object(export_sites, "getEntityLookup", side_effect=lambda *a: [
                {"entity": {"id": "1", "name": "Other"}}
            ] if a[3] == "site" else []), \
            patch.object(export_sites, "getAccountSnapshotSitesMap", return_value={}), \
            patch.object(export_sites, "getAllocatedIpsByIp", return_value={}), \
            patch.object(export_sites, "getDhcpRelayGroups", return_value={}), \
            patch.object(export_sites, "getNetworkRangeList", return_value=[]):
        result = args.func(args, None)[0]
    assert result["success"], result
    assert Path(result["output_file"]).name == export_type + ".json"
    assert Path(result["output_file"]).is_file()


@pytest.mark.parametrize("no_suffix", [False, True])
@pytest.mark.parametrize("timestamped", [False, True])
def test_site_csv_filenames(tmp_path, no_suffix, timestamped):
    args = SimpleNamespace(
        output_directory=str(tmp_path), no_account_suffix=no_suffix,
        append_timestamp=timestamped, verbose=False,
    )
    path = Path(export_sites.export_sites_to_csv([], args, "15412"))
    assert path.is_file()
    assert ("_15412" in path.stem) is not no_suffix
    if timestamped:
        assert len(path.stem.rsplit("_", 2)[-2]) == 10


def test_account_free_dependency_name_is_unchanged(tmp_path):
    args = SimpleNamespace(output_directory=str(tmp_path), no_account_suffix=True)
    result = export_deps._finalize_export([], args, "15412", "groups.json")[0]
    assert Path(result["output_file"]).name == "groups.json"
    assert Path(result["output_file"]).is_file()


def test_explicit_output_path_is_preserved(tmp_path):
    expected = tmp_path / "custom_15412.json"
    args = SimpleNamespace(output_file_path=str(expected), no_account_suffix=True)
    assert writeDataToFile([], args, "15412") == str(expected)


@pytest.mark.parametrize("format_type", ["json", "csv"])
def test_unified_filename_generation_preserves_custom_names(format_type):
    args = SimpleNamespace(no_account_suffix=True)
    template = "{base_name}_{account_id}.{ext}"
    assert generate_export_filename(args, "hosts", format_type, "15412", template) == "hosts." + format_type
    setattr(args, format_type + "_filename", "custom_15412")
    assert generate_export_filename(args, "hosts", format_type, "15412", template) == "custom_15412." + format_type


def test_custom_json_filename_preserved(parser, tmp_path):
    args = parser.parse_args([
        "export", "sb_rules", "--no-account-suffix", "--json-filename", "custom_15412",
        "--output-directory", str(tmp_path), "-accountID", "15412",
    ])
    response = {"data": {"policy": {"socketBypass": {"policy": {
        "rules": [], "sections": [], "enabled": True, "revision": {},
    }}}}}
    with patch.object(export_rules, "makeCall", return_value=response):
        result = args.func(args, None)[0]
    assert result["success"], result
    assert Path(result["output_file"]).name == "custom_15412.json"


def test_custom_csv_filename_preserved(tmp_path):
    args = SimpleNamespace(
        output_directory=str(tmp_path), no_account_suffix=True,
        csv_filename="custom_15412.csv", verbose=False,
    )
    path = export_sites.export_sites_to_csv([], args, "15412")
    assert Path(path).name == "custom_15412.csv"


def test_export_all_passes_flag_and_archives_unsuffixed_output(parser, tmp_path):
    args = parser.parse_args([
        "export", "all", "--types", "sb_rules", "--no-account-suffix",
        "-accountID", "15412", "--output-directory", str(tmp_path / "output"),
        "--archive-directory", str(tmp_path / "archive"),
    ])
    seen = []

    def handler(sub_args, configuration):
        seen.append(sub_args.no_account_suffix)
        path = writeDataToFile(
            [], sub_args, "15412", "all_sb_rules_and_sections_{account_id}.json",
        )
        return [{"success": True, "output_file": path}]

    args._export_subparsers.choices["sb_rules"].set_defaults(func=handler)
    with patch.object(export_rules, "_preflight_validate_export_all_credentials", return_value=(True, "")):
        assert args.func(args, None)[0]["success"]
    assert seen == [True]
    for directory in ("output", "archive"):
        assert [p.name for p in (tmp_path / directory).iterdir()] == ["all_sb_rules_and_sections.json"]

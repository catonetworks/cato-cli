"""Offline round-trip regressions for site JSON and CSV source data."""

import copy
import sqlite3
from types import SimpleNamespace

import pytest
from graphql import parse, validate
from schema_utils import load_test_schema

from catocli.parsers.custom.export_sites import export_sites


@pytest.mark.parametrize("json_export", [True, False])
@pytest.mark.parametrize("with_default_interface", [True, False])
def test_native_range_and_routed_range_roundtrip(monkeypatch, json_export, with_default_interface):
    args = SimpleNamespace(verbose=False)
    interfaces = [{"entity": {"id": "iface-1"}, "helperFields": {
        "siteId": "site-1", "interfaceName": "LAN 1", "interfaceId": "1",
        "subnet": "10.0.0.0/24", "isDefault": True,
    }}] if with_default_interface else []
    ranges = [
        {"networkRangeId": "native-1", "name": "Native Range", "rangeType": "Native",
         "subnet": "10.0.0.0/24", "translatedSubnet": "10.0.0.0/24",
         "primaryManagementIp": "10.0.0.1", "gateway": "254.254.254.254",
         "internetOnly": True},
        {"networkRangeId": "routed-1", "name": "Peer", "rangeType": "Routed",
         "subnet": "192.0.2.1", "vlan": 0, "dhcpSettings": {"dhcpType": "DHCP_DISABLED"},
         "primaryManagementIp": "10.0.0.1"},
        {"networkRangeId": "vlan-1", "name": "Users", "rangeType": "VLAN",
         "subnet": "10.1.0.0/24", "translatedSubnet": "172.16.0.0/24", "vlan": 10,
         "localIp": "10.1.0.1"},
    ]
    def lookup(_args, _config, _account, kind, *rest):
        if kind == "site":
            return [{"entity": {"id": "site-1", "name": "Test site"}}]
        if kind == "networkInterface":
            return interfaces
        return [{"entity": {"id": r["networkRangeId"]},
                 "helperFields": {"interfaceName": "LAN 1"}} for r in ranges]

    monkeypatch.setattr(export_sites, "getAccountID", lambda *a: "account-123")
    monkeypatch.setattr(export_sites, "load_cli_settings", lambda: {"export_by_socket_type": ["SOCKET"]})
    monkeypatch.setattr(export_sites, "getEntityLookup", lookup)
    monkeypatch.setattr(export_sites, "getAccountSnapshotSitesMap", lambda *a: {
        "site-1": {"infoSiteSnapshot": {"name": "Test site", "connType": "SOCKET", "interfaces": []}}})
    monkeypatch.setattr(export_sites, "getDhcpRelayGroups", lambda *a: {})
    monkeypatch.setattr(export_sites, "getNetworkRangeList", lambda *a: copy.deepcopy(ranges))
    monkeypatch.setattr(export_sites, "getWifiSsidList", lambda *a: [])
    monkeypatch.setattr(export_sites, "getSiteGeneralDetails", lambda *a: {})
    captured = {}
    def write(data, *a, **kwargs):
        captured.update(data)
        return "socket_sites.json"
    monkeypatch.setattr(export_sites, "writeDataToFile", write)
    if json_export:
        result = export_sites.export_socket_site_to_json(args, None)
        assert result[0]["success"], result
        data = captured
    else:
        data = export_sites.get_processed_site_data(args, None)
    native = data["sites"][0]["native_range"]
    assert native["subnet"] == "10.0.0.0/24"
    assert native["local_ip"] == "10.0.0.1"
    assert native["translated_subnet"] is None
    assert native["gateway"] is None
    assert native["internet_only"] is True
    if with_default_interface:
        exported_ranges = {r["name"]: r for r in data["sites"][0]["lan_interfaces"][0]["network_ranges"]}
        peer = exported_ranges["Peer"]
        assert peer["subnet"] == "192.0.2.1/32"
        assert peer["vlan"] is None
        assert peer["dhcp_settings"]["dhcp_type"] is None
        assert peer["local_ip"] is None
        assert exported_ranges["Users"]["translated_subnet"] == "172.16.0.0/24"


@pytest.mark.parametrize("city,country,state,expected", [
    ("Hyderābād", "IN", "IN-TG", "Hyderabad"),
    ("San Luis Potosi", "MX", "MX-SLP", "San Luis Potosí"),
    ("Unknown town", "ZZ", None, "Unknown town"),
    ("東京", "JP", None, "東京"),
    (None, None, None, None),
])
def test_canonical_city_preserves_catalog_spelling(city, country, state, expected):
    assert export_sites.resolve_canonical_city(city, country, state) == expected


def test_city_lookup_uses_read_only_database(monkeypatch):
    export_sites._CITY_CACHE.clear()
    calls = []
    def unavailable(path, **kwargs):
        calls.append((path, kwargs))
        raise sqlite3.OperationalError("missing database")
    monkeypatch.setattr(sqlite3, "connect", unavailable)
    assert export_sites.resolve_canonical_city("Unavailable city", "ZZ", None) == "Unavailable city"
    assert len(calls) == 1
    assert calls[0][0].endswith("?mode=ro")
    assert calls[0][1] == {"uri": True}


def test_network_range_query_validates_against_schema(monkeypatch):
    def call(args, config, payload):
        assert not validate(load_test_schema(), parse(payload["query"]))
        assert payload["variables"] == {"accountID": "account-123", "input": {"site": {"by": "ID", "input": "site-1"}}}
        return {"data": {"site": {"networkRangeList": {"items": [], "total": 0}}}}
    monkeypatch.setattr(export_sites, "makeCall", call)
    assert export_sites.getNetworkRangeList(SimpleNamespace(), None, "account-123", "site-1") == []

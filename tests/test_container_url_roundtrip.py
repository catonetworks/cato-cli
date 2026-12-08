"""Container export<->import round-trip regressions (no live API).

Covers URL-synced IP-range and FQDN containers, whose sync settings and
notification destinations must survive export -> --strip-ids -> import:

  * export --strip-ids drops the top-level id AND the embedded notification-ref
    ids (leaving name) so sync destinations resolve by NAME on another tenant;
  * import dispatches URL-mode items to createFromURL/updateFromURL (not the
    INLINE createFromList) and maps sync_data + notifications into the input;
  * a URL-synced container with no notification destination is rejected up front
    (the Cato API requires at least one).
"""

import unittest

from catocli.parsers.custom.export_deps import export_deps
from catocli.parsers.custom.import_to_api import specs
from catocli.parsers.custom.import_to_api.engine import resolve_payload


def _url_container(name="sblam"):
    """An exported URL-synced IP-range container as export_deps builds it."""
    return {
        "id": "6080810255483712148",
        "name": name,
        "description": "",
        "mode": "URL",
        "values": [],
        "file_type": "CSV",
        "sync_data": {
            "url": "https://example.com/blocklist.txt",
            "time_interval": 2,
            "time_unit": "HOUR",
            "notifications": {
                "mailing_list": [{"id": "900000013", "name": "Cato email only"}],
                "subscription_group": [],
                "webhook": [],
            },
        },
    }


def _inline_container(name="IP block list"):
    return {
        "id": "2487591994209947093",
        "name": name,
        "description": "",
        "mode": "INLINE",
        "values": [{"from": "3.167.237.105", "to": "3.167.237.105"}],
    }


class ContainerStripIdsTest(unittest.TestCase):
    def test_strip_drops_container_and_notification_ids(self):
        stripped = export_deps.strip_ip_range_containers_ids(
            [_url_container(), _inline_container()]
        )
        url, inline = stripped
        # top-level ids gone on both
        self.assertNotIn("id", url)
        self.assertNotIn("id", inline)
        # notification ref is name-only now
        refs = url["sync_data"]["notifications"]["mailing_list"]
        self.assertEqual(refs, [{"name": "Cato email only"}])
        self.assertEqual(url["sync_data"]["notifications"]["subscription_group"], [])
        # sync scalars preserved
        self.assertEqual(url["sync_data"]["url"], "https://example.com/blocklist.txt")
        self.assertEqual(url["sync_data"]["time_interval"], 2)

    def test_strip_does_not_mutate_input(self):
        original = _url_container()
        export_deps.strip_ip_range_containers_ids([original])
        # original still carries its id and the notification id
        self.assertEqual(original["id"], "6080810255483712148")
        self.assertEqual(
            original["sync_data"]["notifications"]["mailing_list"][0]["id"],
            "900000013",
        )

    def test_fqdn_strip_leaves_inline_untouched(self):
        inline = _inline_container("FQDN Block List")
        inline.pop("values")
        inline["values"] = ["example.com"]
        (out,) = export_deps.strip_fqdn_containers_ids([inline])
        self.assertNotIn("id", out)
        self.assertEqual(out["values"], ["example.com"])
        self.assertNotIn("sync_data", out)


class ContainerImportBuildTest(unittest.TestCase):
    def test_url_item_selects_createfromurl_payload(self):
        spec = specs.TYPE_SPECS["ip_range_containers"]
        self.assertEqual(
            resolve_payload(spec["create_payload"], _url_container()),
            "mutation.container.ipAddressRange.createFromURL",
        )
        self.assertEqual(
            resolve_payload(spec["create_payload"], _inline_container()),
            "mutation.container.ipAddressRange.createFromList",
        )

    def test_url_create_maps_syncdata_and_notifications_by_name(self):
        # a --strip-ids export carries name-only refs; import with --ref-by-name
        raw = export_deps.strip_ip_range_containers_ids([_url_container()])[0]
        ctx = {"ref_by_name": True, "account_id": "acct"}
        variables = specs._iprc_create(raw, ctx)
        inp = variables["createIpAddressRangeContainerFromUrlInput"]
        self.assertEqual(inp["name"], "sblam")
        self.assertEqual(inp["fileType"], "CSV")
        sync = inp["syncData"]
        self.assertEqual(sync["url"], "https://example.com/blocklist.txt")
        self.assertEqual(sync["timeInterval"], 2)
        self.assertEqual(sync["timeUnit"], "HOUR")
        self.assertEqual(
            sync["notifications"]["mailingList"],
            [{"by": "NAME", "input": "Cato email only"}],
        )
        self.assertEqual(sync["notifications"]["subscriptionGroup"], [])

    def test_inline_create_uses_fromlist_input(self):
        ctx = {"ref_by_name": False, "account_id": "acct"}
        variables = specs._iprc_create(_inline_container(), ctx)
        self.assertIn("createIpAddressRangeContainerFromListInput", variables)
        self.assertNotIn("createIpAddressRangeContainerFromUrlInput", variables)

    def test_url_update_uses_ref_and_fromurl_input(self):
        raw = _url_container()
        ctx = {"ref_by_name": False, "account_id": "acct"}
        variables = specs._iprc_update(raw, "target-id-123", ctx)
        inp = variables["updateIpAddressRangeContainerFromUrlInput"]
        self.assertEqual(inp["ref"], {"by": "ID", "input": "target-id-123"})
        # without --ref-by-name the notification resolves by exported id
        self.assertEqual(
            inp["syncData"]["notifications"]["mailingList"],
            [{"by": "ID", "input": "900000013"}],
        )

    def test_url_without_notification_is_rejected(self):
        raw = _url_container()
        raw["sync_data"]["notifications"] = {
            "mailing_list": [], "subscription_group": [], "webhook": []
        }
        ctx = {"ref_by_name": True, "account_id": "acct"}
        with self.assertRaises(ValueError):
            specs._iprc_create(raw, ctx)

    def test_fqdn_url_create_maps_input(self):
        raw = _url_container("fqdn-url")
        ctx = {"ref_by_name": True, "account_id": "acct"}
        variables = specs._fqdn_create(raw, ctx)
        self.assertIn("createFqdnContainerFromUrlInput", variables)
        self.assertEqual(
            resolve_payload(specs.TYPE_SPECS["fqdn_containers"]["create_payload"], raw),
            "mutation.container.fqdn.createFromURL",
        )


if __name__ == "__main__":
    unittest.main()

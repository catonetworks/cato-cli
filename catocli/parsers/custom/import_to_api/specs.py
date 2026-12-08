"""Per-type import specifications for `catocli import <type>`.

Each spec maps an exported config_data item onto the input variables of a
generated create (and optional update) mutation, plus the list query used to
detect existing items by name. The GraphQL query strings live in the generated
queryPayloads/*.json files referenced here by their dotted operation name - they
are never embedded in this file.

Spec fields:
  command        CLI subcommand name (= config_data file stem)
  label          human label for summaries
  create_payload dotted operation name of the create mutation
  build_create   fn(raw, ctx) -> variables dict (excluding accountId)
  list_payload   dotted operation name of the list query (or None)
  list_vars      static extra variables for the list query (excluding accountId)
  list_path      key path from response["data"] to the items array
  update_payload dotted operation name of the update mutation (or None)
  build_update   fn(raw, existing_id, ctx) -> variables dict (excluding accountId)
  name_of        fn(raw) -> display name
  item_key       fn(raw) -> comparable key for existence match
  existing_key   fn(entry) -> comparable key for existence match
  existing_id    fn(entry) -> id (or natural key) used by build_update
  skip_item      fn(raw) -> (bool, reason) for items to skip up front
  warn           one-line caveat printed at run start
"""

from .engine import make_ref


def _lower_name(obj):
    return (obj.get("name") or "").strip().lower()


def _desc(raw):
    return raw.get("description") or ""


# --------------------------------------------------------------------------
# containers: shared INLINE/URL helpers (fqdn + ip_range)
# --------------------------------------------------------------------------
def _container_is_url(raw):
    """A container is URL-synced when exported as mode URL (or carrying sync_data)."""
    return (raw.get("mode") == "URL") or bool(raw.get("sync_data"))


def _container_sync_data(raw, ctx):
    """Map an exported snake_case sync_data block onto the GraphQL CreateContainerSyncDataInput."""
    rbn = ctx["ref_by_name"]
    sd = raw.get("sync_data") or {}
    notif = sd.get("notifications") or {}

    def refs(key):
        return [make_ref(r, rbn) for r in (notif.get(key) or [])]

    return {
        "url": sd.get("url"),
        "timeInterval": sd.get("time_interval"),
        "timeUnit": sd.get("time_unit"),
        "notifications": {
            "mailingList": refs("mailing_list"),
            "subscriptionGroup": refs("subscription_group"),
            "webhook": refs("webhook"),
        },
    }


def _container_require_notification(raw):
    """The Cato API rejects a URL-synced container with no notification method."""
    notif = (raw.get("sync_data") or {}).get("notifications") or {}
    if not any(notif.get(k) for k in ("mailing_list", "subscription_group", "webhook")):
        raise ValueError(
            "URL-synced container '{}' needs at least one notification destination "
            "(mailing_list/subscription_group/webhook); the Cato API rejects none.".format(
                raw.get("name")
            )
        )


# --------------------------------------------------------------------------
# global_ip_ranges
# --------------------------------------------------------------------------
def _gir_create(raw, ctx):
    return {"createGlobalIpRangeInput": [{
        "name": raw["name"],
        "description": _desc(raw),
        "ipRange": raw["ipRange"],
    }]}


def _gir_update(raw, existing_id, ctx):
    return {"updateGlobalIpRangeInput": [{
        "id": existing_id,
        "name": raw["name"],
        "description": _desc(raw),
        "ipRange": raw["ipRange"],
    }]}


# --------------------------------------------------------------------------
# custom_applications
# --------------------------------------------------------------------------
def _app_input(raw, ctx):
    data = {
        "name": raw["name"],
        "description": _desc(raw),
        "criteria": raw.get("criteria", []),
    }
    category = raw.get("category") or []
    if category:
        data["category"] = [make_ref(c, ctx["ref_by_name"]) for c in category]
    return data


def _app_create(raw, ctx):
    return {"addCustomApplicationInput": _app_input(raw, ctx)}


def _app_update(raw, existing_id, ctx):
    data = _app_input(raw, ctx)
    data["id"] = existing_id
    return {"updateCustomApplicationInput": data}


# --------------------------------------------------------------------------
# fqdn_containers
# --------------------------------------------------------------------------
def _fqdn_create_payload(raw):
    return ("mutation.container.fqdn.createFromURL" if _container_is_url(raw)
            else "mutation.container.fqdn.createFromList")


def _fqdn_update_payload(raw):
    return ("mutation.container.fqdn.updateFromURL" if _container_is_url(raw)
            else "mutation.container.fqdn.updateFromList")


def _fqdn_create(raw, ctx):
    if _container_is_url(raw):
        _container_require_notification(raw)
        return {"createFqdnContainerFromUrlInput": {
            "name": raw["name"],
            "description": _desc(raw),
            "fileType": raw.get("file_type", "CSV"),
            "syncData": _container_sync_data(raw, ctx),
        }}
    return {"createFqdnContainerFromListInput": {
        "name": raw["name"],
        "description": _desc(raw),
        "values": raw.get("values", []),
    }}


def _fqdn_update(raw, existing_id, ctx):
    if _container_is_url(raw):
        _container_require_notification(raw)
        return {"updateFqdnContainerFromUrlInput": {
            "ref": {"by": "ID", "input": existing_id},
            "description": _desc(raw),
            "fileType": raw.get("file_type", "CSV"),
            "syncData": _container_sync_data(raw, ctx),
        }}
    return {"updateFqdnContainerFromListInput": {
        "ref": {"by": "ID", "input": existing_id},
        "description": _desc(raw),
        "values": raw.get("values", []),
    }}


# --------------------------------------------------------------------------
# ip_range_containers
# --------------------------------------------------------------------------
def _iprc_create_payload(raw):
    return ("mutation.container.ipAddressRange.createFromURL" if _container_is_url(raw)
            else "mutation.container.ipAddressRange.createFromList")


def _iprc_update_payload(raw):
    return ("mutation.container.ipAddressRange.updateFromURL" if _container_is_url(raw)
            else "mutation.container.ipAddressRange.updateFromList")


def _iprc_create(raw, ctx):
    if _container_is_url(raw):
        _container_require_notification(raw)
        return {"createIpAddressRangeContainerFromUrlInput": {
            "name": raw["name"],
            "description": _desc(raw),
            "fileType": raw.get("file_type", "CSV"),
            "syncData": _container_sync_data(raw, ctx),
        }}
    return {"createIpAddressRangeContainerFromListInput": {
        "name": raw["name"],
        "description": _desc(raw),
        "values": raw.get("values", []),
    }}


def _iprc_update(raw, existing_id, ctx):
    if _container_is_url(raw):
        _container_require_notification(raw)
        return {"updateIpAddressRangeContainerFromUrlInput": {
            "ref": {"by": "ID", "input": existing_id},
            "description": _desc(raw),
            "fileType": raw.get("file_type", "CSV"),
            "syncData": _container_sync_data(raw, ctx),
        }}
    return {"updateIpAddressRangeContainerFromListInput": {
        "ref": {"by": "ID", "input": existing_id},
        "description": _desc(raw),
        "values": raw.get("values", []),
    }}


# --------------------------------------------------------------------------
# mailing_lists
# --------------------------------------------------------------------------
def _ml_create(raw, ctx):
    return {"createMailingListInput": {
        "name": raw["name"],
        "address": raw.get("address", []),
        "admin": [make_ref(a, ctx["ref_by_name"]) for a in raw.get("admin", [])],
    }}


def _ml_update(raw, existing_id, ctx):
    return {"updateMailingListInput": {
        "mailingList": {"by": "ID", "input": existing_id},
        "name": raw["name"],
        "address": raw.get("address", []),
        "admin": [make_ref(a, ctx["ref_by_name"]) for a in raw.get("admin", [])],
    }}


def _ml_skip(raw):
    # System lists (e.g. "All Admins", id -100) carry no address/admin and
    # cannot be recreated. Terraform skips them the same way.
    if not raw.get("address") and not raw.get("admin"):
        return True, "system/empty mailing list (no address or admin)"
    return False, None


# --------------------------------------------------------------------------
# webhooks
# --------------------------------------------------------------------------
def _wh_input(raw, ctx):
    data = {
        "name": raw["name"],
        "enabled": raw.get("enabled", True),
        "url": raw["url"],
    }
    if raw.get("requestMethod") is not None:
        data["requestMethod"] = raw["requestMethod"]
    if raw.get("body") is not None:
        data["body"] = raw["body"]
    if raw.get("header"):
        data["header"] = raw["header"]
    if raw.get("responseMapping"):
        data["responseMapping"] = raw["responseMapping"]
    # related webhook: export only carries the id; by-name needs the referenced
    # webhook's name which the export does not include, so always use the id.
    if raw.get("relatedWebhookId"):
        data["relatedWebhookRef"] = {"by": "ID", "input": raw["relatedWebhookId"]}
    return data


def _wh_create(raw, ctx):
    return {"createWebhookInput": _wh_input(raw, ctx)}


def _wh_update(raw, existing_id, ctx):
    data = _wh_input(raw, ctx)
    data["webhook"] = {"by": "ID", "input": existing_id}
    return {"updateWebhookInput": data}


# --------------------------------------------------------------------------
# subscription_groups
# --------------------------------------------------------------------------
def _sg_create(raw, ctx):
    rbn = ctx["ref_by_name"]
    return {"createSubscriptionGroupInput": {
        "name": raw["name"],
        "mailingList": [make_ref(m, rbn) for m in raw.get("mailing_list", [])],
        "integration": [make_ref(i, rbn) for i in raw.get("integration", [])],
    }}


def _sg_update(raw, existing_id, ctx):
    rbn = ctx["ref_by_name"]
    return {"updateSubscriptionGroupInput": {
        "subscriptionGroup": {"by": "ID", "input": existing_id},
        "name": raw["name"],
        "mailingList": [make_ref(m, rbn) for m in raw.get("mailing_list", [])],
        "integration": [make_ref(i, rbn) for i in raw.get("integration", [])],
    }}


# --------------------------------------------------------------------------
# dhcp_relay_groups
# --------------------------------------------------------------------------
def _server_list(raw):
    server = raw.get("server")
    if server is None:
        return []
    return server if isinstance(server, list) else [server]


def _dhcp_create(raw, ctx):
    return {"networkConfigDhcpCreateRelayGroupInput": {
        "relayGroup": [{"name": raw["name"], "server": _server_list(raw)}],
    }}


def _dhcp_update(raw, existing_id, ctx):
    return {"networkConfigDhcpUpdateRelayGroupInput": {
        "relayGroup": [{"id": existing_id, "name": raw["name"], "server": _server_list(raw)}],
    }}


# --------------------------------------------------------------------------
# allocated_ips  (weak fit: addAllocatedIp allocates a NEW ip; no ip/name input)
# --------------------------------------------------------------------------
def _aip_create(raw, ctx):
    return {"popLocationAddAllocatedIpInput": {
        "description": _desc(raw),
        "popLocation": make_ref(raw.get("popLocation", {}), ctx["ref_by_name"]),
        "type": raw.get("allocationType"),
    }}


def _aip_update(raw, existing_id, ctx):
    # Only the description is updatable, keyed by the allocated ip.
    return {"popLocationUpdateAllocatedIpDescriptionInput": {
        "ip": existing_id,
        "description": _desc(raw),
    }}


def _aip_item_key(raw):
    return (raw.get("description") or "").strip().lower()


def _aip_existing_key(entry):
    return (entry.get("description") or "").strip().lower()


# --------------------------------------------------------------------------
# groups
# --------------------------------------------------------------------------
_GROUP_MEMBERS_LIST = {"paging": {"from": 1, "limit": 1}}


def _group_members(raw, ctx):
    rbn = ctx["ref_by_name"]
    return [make_ref(m, rbn, member_type=m.get("type")) for m in raw.get("members", [])]


def _group_create(raw, ctx):
    return {
        "createGroupInput": {
            "name": raw["name"],
            "description": _desc(raw),
            "members": _group_members(raw, ctx),
        },
        "groupMembersListInput": _GROUP_MEMBERS_LIST,
    }


def _group_update(raw, existing_id, ctx):
    return {
        "updateGroupInput": {
            "group": {"by": "ID", "input": existing_id},
            "name": raw["name"],
            "description": _desc(raw),
            "members": _group_members(raw, ctx),
        },
        "groupMembersListInput": _GROUP_MEMBERS_LIST,
    }


# --------------------------------------------------------------------------
# Registry
# --------------------------------------------------------------------------
_DEFAULTS = {
    "name_of": lambda raw: raw.get("name"),
    "item_key": _lower_name,
    "existing_key": _lower_name,
    "existing_id": lambda entry: entry.get("id"),
    "list_vars": {},
    "update_payload": None,
    "build_update": None,
    "skip_item": None,
    "warn": None,
}


def _spec(**kwargs):
    spec = dict(_DEFAULTS)
    spec.update(kwargs)
    return spec


TYPE_SPECS = {
    "global_ip_ranges": _spec(
        command="global_ip_ranges",
        label="Global IP Ranges",
        create_payload="mutation.object.createGlobalIpRangeBulk",
        build_create=_gir_create,
        update_payload="mutation.object.updateGlobalIpRangeBulk",
        build_update=_gir_update,
        list_payload="query.object.globalIpRangeList",
        list_path=["object", "globalIpRangeList", "items"],
    ),
    "custom_applications": _spec(
        command="custom_applications",
        label="Custom Applications",
        create_payload="mutation.customAppData.addCustomApplication",
        build_create=_app_create,
        update_payload="mutation.customAppData.updateCustomApplication",
        build_update=_app_update,
        list_payload="query.customAppData.customApplicationList",
        list_vars={"customApplicationListInput": {"paging": {"from": 1, "limit": 1000}}},
        list_path=["customAppData", "customApplicationList", "items"],
    ),
    "fqdn_containers": _spec(
        command="fqdn_containers",
        label="FQDN Containers",
        create_payload=_fqdn_create_payload,
        build_create=_fqdn_create,
        update_payload=_fqdn_update_payload,
        build_update=_fqdn_update,
        list_payload="query.container.list",
        list_vars={"containerSearchInput": {"types": ["FQDN"]}},
        list_path=["container", "list", "containers"],
    ),
    "ip_range_containers": _spec(
        command="ip_range_containers",
        label="IP Address Range Containers",
        create_payload=_iprc_create_payload,
        build_create=_iprc_create,
        update_payload=_iprc_update_payload,
        build_update=_iprc_update,
        list_payload="query.container.list",
        list_vars={"containerSearchInput": {"types": ["IP_RANGE"]}},
        list_path=["container", "list", "containers"],
    ),
    "mailing_lists": _spec(
        command="mailing_lists",
        label="Mailing Lists",
        create_payload="mutation.notification.createMailingList",
        build_create=_ml_create,
        update_payload="mutation.notification.updateMailingList",
        build_update=_ml_update,
        list_payload="query.notification.mailingListList",
        list_path=["notification", "mailingListList", "items"],
        skip_item=_ml_skip,
    ),
    "webhooks": _spec(
        command="webhooks",
        label="Webhooks",
        create_payload="mutation.notification.integration.createWebhook",
        build_create=_wh_create,
        update_payload="mutation.notification.integration.updateWebhook",
        build_update=_wh_update,
        list_payload="query.notification.integration.webhookList",
        list_path=["notification", "integration", "webhookList", "items"],
        warn="webhook auth secrets are not exported; created webhooks may need auth completed manually",
    ),
    "subscription_groups": _spec(
        command="subscription_groups",
        label="Subscription Groups",
        create_payload="mutation.notification.createSubscriptionGroup",
        build_create=_sg_create,
        update_payload="mutation.notification.updateSubscriptionGroup",
        build_update=_sg_update,
        list_payload="query.notification.subscriptionGroupList",
        list_path=["notification", "subscriptionGroupList", "items"],
    ),
    "dhcp_relay_groups": _spec(
        command="dhcp_relay_groups",
        label="DHCP Relay Groups",
        create_payload="mutation.networkConfig.dhcp.createRelayGroup",
        build_create=_dhcp_create,
        update_payload="mutation.networkConfig.dhcp.updateRelayGroup",
        build_update=_dhcp_update,
        list_payload="query.networkConfig.dhcp.relayGroupList",
        list_vars={"networkConfigDhcpRelayGroupListInput": {"paging": {"from": 1, "limit": 1000}}},
        list_path=["networkConfig", "dhcp", "relayGroupList", "items"],
    ),
    "allocated_ips": _spec(
        command="allocated_ips",
        label="Allocated IPs",
        create_payload="mutation.popLocationMutations.addAllocatedIp",
        build_create=_aip_create,
        update_payload="mutation.popLocationMutations.updateAllocatedIpDescription",
        build_update=_aip_update,
        list_payload="query.popLocations.allocatedIpList",
        list_path=["popLocations", "allocatedIpList", "allocatedIp"],
        item_key=_aip_item_key,
        existing_key=_aip_existing_key,
        existing_id=lambda entry: entry.get("ip"),
        warn="addAllocatedIp allocates a NEW IP (the exported IP/allocationType cannot be "
             "reproduced); SYSTEM allocations are typically not customer-creatable. "
             "Existence is matched by description; --upsert only patches the description.",
    ),
    "groups": _spec(
        command="groups",
        label="Groups",
        create_payload="mutation.groups.createGroup",
        build_create=_group_create,
        update_payload="mutation.groups.updateGroup",
        build_update=_group_update,
        list_payload="query.groups.groupList",
        list_vars={"groupMembersListInput": _GROUP_MEMBERS_LIST},
        list_path=["groups", "groupList", "items"],
    ),
}

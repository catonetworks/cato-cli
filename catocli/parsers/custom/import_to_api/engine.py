"""Shared engine for `catocli import <type>` API-create commands.

Reads an exported config_data JSON array and creates each item directly in the
Cato API, one at a time. The GraphQL operations themselves are NOT defined here:
they are loaded at runtime from the generated queryPayloads/*.json files (the
output of schema/importSchema.py), so schema regeneration flows through
automatically. The only type-specific logic lives in specs.py (mapping an
exported item's fields onto a mutation's input variables).

Duplicate handling (matched by name against the target account):
  * default        -> fail that item and log it, but continue the run
  * --skip-if-exists -> silently skip existing items
  * --upsert       -> update the existing item in place

--ref-by-name resolves object references (groups, mailing lists, integrations,
pop locations, ...) by NAME in the target account instead of by the exported id,
so an export can be imported into a different account.
"""

import json
import os

from catocli.Utils.graphql_utils import loadJSON
from ..customLib import makeCall, getAccountID


def load_json_array(path):
    """Load an exported config_data file and return its top-level list."""
    if not os.path.exists(path):
        raise FileNotFoundError("JSON file not found: {}".format(path))
    with open(path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if isinstance(data, list):
        return data
    raise ValueError(
        "Expected a JSON array of items at the top level of {} (got {})".format(
            path, type(data).__name__
        )
    )


def resolve_payload(payload, raw):
    """Resolve a spec payload field to a dotted operation name.

    A spec may provide a fixed string, or a callable(raw) -> name so the
    operation can vary per item (e.g. a container's create mutation depends on
    whether it is an INLINE list or a URL-synced source).
    """
    return payload(raw) if callable(payload) else payload


def build_body(payload_name, variables):
    """Build a GraphQL request body from a generated queryPayloads/*.json file.

    payload_name is the dotted operation file stem, e.g.
    "mutation.object.createGlobalIpRangeBulk". The query string and
    operationName come straight from the generated payload; only the variables
    are supplied by the caller.
    """
    payload = loadJSON("queryPayloads/" + payload_name + ".json")
    return {
        "query": payload["query"],
        "operationName": payload["operationName"],
        "variables": variables,
    }


def safe_make_call(args, configuration, body):
    """Call the API without ever aborting the run.

    Returns (ok, response, error_message). makeCall raises on GraphQL errors
    (e.g. duplicate name); we trap that (and a defensive SystemExit) so a single
    failing item never kills the whole import.
    """
    try:
        response = makeCall(args, configuration, body)
        return True, response, None
    except SystemExit as exc:  # defensive: generated client historically exited
        return False, None, "client exited: {}".format(exc)
    except Exception as exc:  # noqa: BLE001 - per-item failures must not abort
        return False, None, str(exc)


def make_ref(ref, ref_by_name, member_type=None):
    """Turn an exported {id, name} reference into an ObjectRef input.

    Without --ref-by-name we trust the exported id; with it we resolve by name
    in the target account. member_type (for typed group members) is passed
    through when supplied.
    """
    ref = ref or {}
    if ref_by_name:
        out = {"by": "NAME", "input": ref.get("name")}
    else:
        out = {"by": "ID", "input": ref.get("id")}
    if member_type is not None:
        out["type"] = member_type
    return out


def _dig(node, path):
    """Walk a dict down a list of keys, tolerating missing/None nodes."""
    for key in path:
        if not isinstance(node, dict):
            return None
        node = node.get(key)
    return node


def fetch_existing(spec, args, configuration, account_id):
    """Return {match_key: existing_item} for the target account, for idempotency.

    Raise on lookup failure so imports cannot create duplicates blindly.
    """
    list_payload = spec.get("list_payload")
    if not list_payload:
        return {}
    variables = {"accountId": account_id}
    variables.update(spec.get("list_vars", {}))
    body = build_body(list_payload, variables)
    ok, response, err = safe_make_call(args, configuration, body)
    if not ok:
        raise RuntimeError("Could not read existing items: {}".format(err))
    items = _dig(response.get("data", {}), spec["list_path"])
    if not isinstance(items, list):
        raise ValueError("Existing-item lookup did not return an item list")
    existing = {}
    for item in items:
        key = spec["existing_key"](item)
        if key is not None:
            existing[key] = item
    return existing


def _preview(body):
    print(json.dumps(body, indent=2))


def _print_summary(label, created, skipped, failed, upserted, dry_run):
    verb = "WOULD " if dry_run else ""
    line = "=" * 60
    print("\n" + line)
    print(" IMPORT SUMMARY - {}".format(label))
    print(line)
    print("  {}created:  {}".format(verb.lower(), len(created)))
    print("  {}upserted: {}".format(verb.lower(), len(upserted)))
    print("  skipped:  {}".format(len(skipped)))
    print("  failed:   {}".format(len(failed)))
    if failed:
        print("  failures:")
        for name, reason in failed:
            print("    - {}: {}".format(name, reason))
    print(line + "\n")
    return [{
        "success": len(failed) == 0,
        "created": len(created),
        "upserted": len(upserted),
        "skipped": len(skipped),
        "failed": len(failed),
        "failures": [{"name": n, "error": r} for n, r in failed],
        "dry_run": dry_run,
    }]


def run(spec, args, configuration):
    """Execute an import for one config type described by `spec`."""
    label = spec["label"]
    try:
        account_id = getAccountID(args, configuration)
    except Exception as exc:  # noqa: BLE001
        print("ERROR: {}".format(exc))
        return [{"success": False, "error": str(exc)}]
    configuration.accountID = account_id

    skip_if_exists = getattr(args, "skip_if_exists", False)
    upsert = getattr(args, "upsert", False)
    if skip_if_exists and upsert:
        msg = "--skip-if-exists and --upsert are mutually exclusive"
        print("ERROR: {}".format(msg))
        return [{"success": False, "error": msg}]

    dry_run = getattr(args, "dry_run", False)
    ref_by_name = getattr(args, "ref_by_name", False)
    ctx = {"ref_by_name": ref_by_name, "account_id": account_id}

    try:
        items = load_json_array(args.json_file)
    except Exception as exc:  # noqa: BLE001
        print("ERROR: {}".format(exc))
        return [{"success": False, "error": str(exc)}]

    line = "=" * 60
    print(line)
    print(" catocli import {} ({} item(s))".format(spec["command"], len(items)))
    print("   account: {}  mode: {}".format(
        account_id,
        "upsert" if upsert else ("skip-if-exists" if skip_if_exists else "create (fail on duplicate)"),
    ))
    if ref_by_name:
        print("   --ref-by-name: object references resolved by NAME in target account")
    if dry_run:
        print("   --dry-run: no API calls will be made")
    if spec.get("warn"):
        print("   NOTE: {}".format(spec["warn"]))
    print(line)

    created, skipped, failed, upserted = [], [], [], []

    if not items:
        print("  No items in file; nothing to do.")
        return _print_summary(label, created, skipped, failed, upserted, dry_run)

    try:
        existing = {} if dry_run else fetch_existing(spec, args, configuration, account_id)
    except Exception as exc:
        print("ERROR: {}".format(exc))
        return [{"success": False, "error": str(exc)}]

    for index, raw in enumerate(items, start=1):
        name = "item {}".format(index)
        try:
            if not isinstance(raw, dict):
                raise ValueError("Expected an object")
            name = spec["name_of"](raw) or name
            skip_item = spec.get("skip_item")
            if skip_item:
                do_skip, reason = skip_item(raw)
                if do_skip:
                    print("  SKIP   {}: {}".format(name, reason))
                    skipped.append(name)
                    continue

            key = spec["item_key"](raw)
            if key in existing:
                if skip_if_exists:
                    print("  SKIP   {}: already exists".format(name))
                    skipped.append(name)
                    continue
                if upsert:
                    if not spec.get("update_payload"):
                        print("  FAIL   {}: upsert not supported for this type".format(name))
                        failed.append((name, "upsert unsupported"))
                        continue
                    existing_id = spec["existing_id"](existing[key])
                    variables = {"accountId": account_id}
                    variables.update(spec["build_update"](raw, existing_id, ctx))
                    body = build_body(resolve_payload(spec["update_payload"], raw), variables)
                    if dry_run:
                        print("  WOULD UPSERT {}".format(name))
                        _preview(body)
                        upserted.append(name)
                        continue
                    ok, _, err = safe_make_call(args, configuration, body)
                    if ok:
                        print("  UPSERT {}".format(name))
                        upserted.append(name)
                    else:
                        print("  FAIL   {}: {}".format(name, err))
                        failed.append((name, err))
                    continue
                # default: fail but continue
                print("  FAIL   {}: already exists (use --skip-if-exists or --upsert)".format(name))
                failed.append((name, "already exists"))
                continue

            variables = {"accountId": account_id}
            variables.update(spec["build_create"](raw, ctx))
            body = build_body(resolve_payload(spec["create_payload"], raw), variables)
            if dry_run:
                print("  WOULD CREATE {}".format(name))
                _preview(body)
                created.append(name)
                continue
            ok, _, err = safe_make_call(args, configuration, body)
            if ok:
                print("  CREATE {}".format(name))
                created.append(name)
            else:
                print("  FAIL   {}: {}".format(name, err))
                failed.append((name, err))
        except Exception as exc:  # noqa: BLE001 - never abort the run
            print("  FAIL   {}: {}".format(name, exc))
            failed.append((name, str(exc)))

    return _print_summary(label, created, skipped, failed, upserted, dry_run)

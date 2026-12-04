"""Register `catocli import <type>` API-create commands.

These attach onto the SAME `import` parent parser created by rule_import_parse,
sitting alongside the existing `import <type>_to_tf` commands. Each reads an
exported config_data JSON array and creates the items directly in the Cato API.
"""

from . import engine
from .specs import TYPE_SPECS


def _make_handler(spec_key):
    def handler(args, configuration):
        return engine.run(TYPE_SPECS[spec_key], args, configuration)
    handler.__name__ = "import_" + spec_key
    return handler


def _usage(name):
    return (
        "catocli import {name} <json_file> [options]\n\n"
        "Examples:\n"
        "  catocli import {name} ./config_data/{name}.json\n"
        "  catocli import {name} ./config_data/{name}.json --skip-if-exists\n"
        "  catocli import {name} ./config_data/{name}.json --upsert --ref-by-name\n"
        "  catocli import {name} ./config_data/{name}.json -t   # dry-run preview"
    ).format(name=name)


def api_import_parse(subparsers, import_parser):
    """Add the API-create import commands to the existing `import` parser."""
    if import_parser is None:
        raise ValueError(
            "Import parser not found. rule_import_parse must run before api_import_parse."
        )

    import_subparsers = None
    for action in import_parser._subparsers._group_actions:
        if hasattr(action, "choices"):
            import_subparsers = action
            break
    if import_subparsers is None:
        raise ValueError("Import subparsers not found in existing import parser.")

    import argparse

    for name, spec in TYPE_SPECS.items():
        parser = import_subparsers.add_parser(
            name,
            help="Create {} in Cato via the API from an exported JSON file".format(spec["label"]),
            description="Import {} from an exported config_data JSON array, creating each "
                        "item directly in the Cato API.".format(spec["label"]),
            usage=_usage(name),
            formatter_class=argparse.RawDescriptionHelpFormatter,
        )
        parser.add_argument("json_file", help="Path to the exported {}.json array".format(name))
        parser.add_argument("-accountID", help="Account ID (defaults to profile / CATO_ACCOUNT_ID)",
                            required=False)
        parser.add_argument("--skip-if-exists", dest="skip_if_exists", action="store_true",
                            help="Silently skip items whose name already exists in the account")
        parser.add_argument("--upsert", action="store_true",
                            help="Update existing items in place instead of failing")
        parser.add_argument("--ref-by-name", dest="ref_by_name", action="store_true",
                            help="Resolve object references by NAME in the target account "
                                 "(strips exported ids; for cross-account imports)")
        parser.add_argument("-t", "--dry-run", dest="dry_run", action="store_true",
                            help="Preview the GraphQL payloads without calling the API")
        parser.add_argument("-v", "--verbose", action="store_true", help="Verbose output")
        parser.set_defaults(func=_make_handler(name))

    return import_parser

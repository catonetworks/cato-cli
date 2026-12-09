"""Regenerate all GraphQL artifacts from the checked-in introspection snapshot."""

import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import catolib
from rollout import filter_exports


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--include-rollout", action="store_true",
                        help="Include @rollout response fields in exported GraphQL payloads")
    args = parser.parse_args()
    os.chdir(ROOT / "schema")
    with open("introspection.json", encoding="utf-8") as handle:
        introspection = json.load(handle)
    with open("rollout_fields.json", encoding="utf-8") as handle:
        rollout_fields = json.load(handle)
    catolib.cleanupBuildArtifacts()
    catolib.parseSchema(introspection)
    missing = [str(path.relative_to(ROOT))
               for operations in catolib.catoApiSchema.values()
               for name in operations
               for path in (ROOT / "models" / f"{name}.json",
                            ROOT / "queryPayloads" / f"{name}.json",
                            ROOT / "queryPayloads" / f"{name}.txt")
               if not path.is_file()]
    if missing:
        raise RuntimeError("Schema generation failed to produce: " + ", ".join(missing))
    catolib.writeCliDriver(catolib.catoApiSchema)
    catolib.writeOperationParsers(catolib.catoApiSchema)
    catolib.writePayloadsJson(catolib.catoApiSchema)
    catolib.writeReadmes(catolib.catoApiSchema)
    if not args.include_rollout:
        filter_exports(introspection, rollout_fields)


if __name__ == "__main__":
    main()

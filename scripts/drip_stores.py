#!/usr/bin/env python3
"""Pop N stores from data/store_queue.json, add them to data/stores.json, and rebuild the site."""

from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
STORES_PATH = ROOT / "data" / "stores.json"
QUEUE_PATH = ROOT / "data" / "store_queue.json"
BUILD_SCRIPT = ROOT / "scripts" / "build_site.py"


def main() -> int:
    parser = argparse.ArgumentParser(description="Drip-publish queued stores into CartShare directory.")
    parser.add_argument("--count", type=int, default=10, help="Number of stores to add (default: 10)")
    parser.add_argument("--dry-run", action="store_true", help="Show what would be added without writing")
    args = parser.parse_args()

    if not QUEUE_PATH.exists():
        print("No store_queue.json found; nothing to add.")
        return 0

    data = json.loads(STORES_PATH.read_text(encoding="utf-8"))
    queue = json.loads(QUEUE_PATH.read_text(encoding="utf-8"))

    if not queue:
        print("Queue is empty; nothing to add.")
        return 0

    existing_ids = {s["id"].lower() for s in data["stores"]}
    existing_slugs = {s["slug"].lower() for s in data["stores"]}
    existing_domains = {s["domain"].lower() for s in data["stores"]}

    added = []
    remaining = []
    for item in queue:
        if len(added) < args.count:
            if (
                item["id"].lower() in existing_ids
                or item["slug"].lower() in existing_slugs
                or item["domain"].lower() in existing_domains
            ):
                continue
            added.append(item)
            existing_ids.add(item["id"].lower())
            existing_slugs.add(item["slug"].lower())
            existing_domains.add(item["domain"].lower())
        else:
            remaining.append(item)

    if not added:
        print("No new unique stores left in queue.")
        if not args.dry_run:
            QUEUE_PATH.write_text("[]\n", encoding="utf-8")
        return 0

    print(f"Selected {len(added)} new stores ({len(remaining)} remaining in queue):")
    for s in added:
        print(f"  + {s['name']} ({s['domain']}) [{s.get('platformAdapter', 'Built-in')}]")

    if args.dry_run:
        return 0

    data["stores"].extend(added)
    data["stores"].sort(key=lambda s: s["name"].lower())
    data["totalStores"] = len(data["stores"])
    data["lastUpdated"] = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d")
    for c in data["categories"]:
        c["count"] = sum(1 for s in data["stores"] if s["category"] == c["slug"])

    STORES_PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    QUEUE_PATH.write_text(json.dumps(remaining, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Rebuild static site, sitemap.xml, llms.txt, llms-full.txt
    subprocess.run([sys.executable, str(BUILD_SCRIPT)], check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

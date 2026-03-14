#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
from pathlib import Path
from datetime import datetime, timezone

SUBDIRS = ["raw", "parsed", "excel", "charts", "reports", "slides", "metadata"]


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Create canonical workspace for an A-share company")
    p.add_argument("root", help="Root private database directory")
    p.add_argument("code", help="6-digit stock code")
    p.add_argument("company_name", help="Company name")
    p.add_argument("--market", default="沪深A股", help="Market folder name")
    return p.parse_args()


def main() -> int:
    args = parse_args()
    code = args.code.strip()
    if not (len(code) == 6 and code.isdigit()):
        raise SystemExit("stock code must be 6 digits")

    company_slug = f"{code}_{args.company_name.strip()}"
    base = Path(args.root).expanduser().resolve() / args.market / company_slug
    for sub in SUBDIRS:
        (base / sub).mkdir(parents=True, exist_ok=True)

    status_path = base / "metadata" / "status.json"
    if not status_path.exists():
        payload = {
            "company_name": args.company_name.strip(),
            "stock_code": code,
            "market": args.market,
            "workspace": str(base),
            "created_at": datetime.now(timezone.utc).isoformat(),
            "last_manifest_refresh": None,
            "last_download_check": None,
            "notes": []
        }
        status_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    print(base)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

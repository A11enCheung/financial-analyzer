#!/usr/bin/env python3
from __future__ import annotations

import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

REPORT_PATTERNS = [
    (r"年年度报告|年度报告|年报", "年度报告"),
    (r"第一季度报告|一季报", "第一季度报告"),
    (r"半年度报告|中报|半年报", "半年度报告"),
    (r"第三季度报告|三季报", "第三季度报告"),
    (r"业绩预告", "业绩预告"),
    (r"业绩快报", "业绩快报"),
]

PERIOD_PATTERNS = [
    (r"(20\d{2})年第一季度", lambda m: f"{m.group(1)}Q1"),
    (r"(20\d{2})年半年度", lambda m: f"{m.group(1)}H1"),
    (r"(20\d{2})年第三季度", lambda m: f"{m.group(1)}Q3"),
    (r"(20\d{2})年年度", lambda m: f"{m.group(1)}FY"),
    (r"(20\d{2})年", lambda m: m.group(1)),
]

ALLOWED_SUFFIXES = {".pdf", ".html", ".htm", ".txt", ".doc", ".docx", ".xls", ".xlsx"}


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(description="Scan raw filings and build an Excel manifest")
    p.add_argument("company_dir", help="Company workspace path")
    return p.parse_args()


def sha256_of(path: Path, block_size: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while True:
            chunk = f.read(block_size)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def classify_report_type(name: str) -> str:
    for pattern, label in REPORT_PATTERNS:
        if re.search(pattern, name):
            return label
    return "其他"


def infer_period(name: str) -> str | None:
    for pattern, fn in PERIOD_PATTERNS:
        m = re.search(pattern, name)
        if m:
            return fn(m)
    return None


def main() -> int:
    args = parse_args()
    company_dir = Path(args.company_dir).expanduser().resolve()
    raw_dir = company_dir / "raw"
    metadata_dir = company_dir / "metadata"
    metadata_dir.mkdir(parents=True, exist_ok=True)

    rows = []
    if raw_dir.exists():
        for path in sorted(raw_dir.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in ALLOWED_SUFFIXES:
                continue
            stat = path.stat()
            fname = path.name
            rows.append(
                {
                    "filename": fname,
                    "relative_path": str(path.relative_to(company_dir)),
                    "suffix": path.suffix.lower(),
                    "size_bytes": stat.st_size,
                    "modified_at_utc": datetime.fromtimestamp(stat.st_mtime, tz=timezone.utc).isoformat(),
                    "report_type": classify_report_type(fname),
                    "report_period": infer_period(fname),
                    "sha256": sha256_of(path),
                }
            )

    df = pd.DataFrame(rows)
    manifest_path = metadata_dir / "file_manifest.xlsx"
    summary = pd.DataFrame(
        [
            {
                "generated_at_utc": datetime.now(timezone.utc).isoformat(),
                "company_dir": str(company_dir),
                "file_count": int(len(df)),
                "distinct_periods": int(df["report_period"].dropna().nunique()) if not df.empty else 0,
            }
        ]
    )

    with pd.ExcelWriter(manifest_path, engine="openpyxl") as writer:
        summary.to_excel(writer, sheet_name="summary", index=False)
        df.to_excel(writer, sheet_name="files", index=False)

    status_path = metadata_dir / "status.json"
    if status_path.exists():
        payload = json.loads(status_path.read_text(encoding="utf-8"))
    else:
        payload = {}
    payload["last_manifest_refresh"] = datetime.now(timezone.utc).isoformat()
    payload["manifest_path"] = str(manifest_path)
    status_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

    print(manifest_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

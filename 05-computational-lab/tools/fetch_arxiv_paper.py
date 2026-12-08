#!/usr/bin/env python3
"""Fetch arXiv paper metadata & scaffold a line-by-line deconstruction note.

Usage:
    python 05-computational-lab/tools/fetch_arxiv_paper.py 0802.3269 --category 02-barriers
"""

from __future__ import annotations

import argparse
import re
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ARXIV_API = "https://export.arxiv.org/api/query?id_list={arxiv_id}"
ATOM_NS = {"atom": "http://www.w3.org/2005/Atom"}


def fetch_metadata(arxiv_id: str) -> dict[str, object]:
    url = ARXIV_API.format(arxiv_id=arxiv_id)
    req = urllib.request.Request(url, headers={"User-Agent": "p-vs-np-research/0.1"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        xml_data = resp.read()
    root = ET.fromstring(xml_data)
    entry = root.find("atom:entry", ATOM_NS)
    if entry is None:
        raise ValueError(f"No arXiv entry found for ID: {arxiv_id}")

    title = " ".join((entry.findtext("atom:title", "", ATOM_NS) or "").split())
    summary = " ".join((entry.findtext("atom:summary", "", ATOM_NS) or "").split())
    published = (entry.findtext("atom:published", "", ATOM_NS) or "")[:10]
    authors = [
        " ".join((a.findtext("atom:name", "", ATOM_NS) or "").split())
        for a in entry.findall("atom:author", ATOM_NS)
    ]
    pdf_url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"
    abs_url = f"https://arxiv.org/abs/{arxiv_id}"
    return {
        "arxiv_id": arxiv_id,
        "title": title,
        "authors": authors,
        "published": published,
        "year": published[:4] if published else "XXXX",
        "summary": summary,
        "pdf_url": pdf_url,
        "abs_url": abs_url,
    }


def slugify(text: str, max_len: int = 48) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug[:max_len].strip("-")


def scaffold_note(meta: dict[str, object], category: str, repo_root: Path) -> Path:
    authors = meta["authors"]
    first_author = str(authors[0]).split()[-1].lower() if authors else "unknown"
    year = str(meta["year"])
    filename = f"{year}-{first_author}-{slugify(str(meta['title']))}.md"
    out_dir = repo_root / "01-literature-map" / "papers" / category
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / filename

    content = f"""# Line-by-Line Deconstruction: {meta['title']}

- **arXiv ID**: `{meta['arxiv_id']}` ([Abstract]({meta['abs_url']}) | [PDF]({meta['pdf_url']}))
- **Authors**: {', '.join(authors)}
- **Published**: {meta['published']}
- **Category**: `{category}`
- **Deconstruction Status**: In Progress

---

## 1. Abstract (Verbatim from arXiv)
> {meta['summary']}

---

## 2. Exact Definitions & Notation Table

| Symbol / Term | Exact Formal Definition | Type / Domain |
| :--- | :--- | :--- |
| | | |

---

## 3. Theorem & Lemma Dependency Graph

```mermaid
flowchart TD
    D1["Def 1"] --> L1["Lemma 1"]
    L1 --> T1["Main Theorem"]
```

---

## 4. Line-by-Line Proof Audit
*(Deconstruct every lemma, quantifier, hidden assumption, and edge case here.)*

---

## 5. Barrier Footprint Analysis

| Barrier | Bypasses? | Exact Mathematical Reason |
| :--- | :--- | :--- |
| **Relativization (BGS 1975)** | | |
| **Natural Proofs (RR 1997)** | | |
| **Algebrization (AW 2009)** | | |

---

## 6. Open Gaps & Reusable Primitives
- **Where does this result stop short of $\\mathbf{{P}} \\neq \\mathbf{{NP}}$?**
- **Reusable lemma / gadget**:
"""
    out_path.write_text(content, encoding="utf-8")
    return out_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Fetch arXiv metadata and scaffold a deconstruction note.")
    parser.add_argument("arxiv_id", help="arXiv identifier (e.g., 0802.3269 or 2009.11514)")
    parser.add_argument(
        "--category",
        default="06-meta-complexity-and-frontiers",
        help="Target subdirectory under 01-literature-map/papers/",
    )
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parents[2]
    meta = fetch_metadata(args.arxiv_id)
    note_path = scaffold_note(meta, args.category, repo_root)
    print(f"Fetched: {meta['title']} ({meta['year']})")
    print(f"Created deconstruction note: {note_path}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Sync dynamic sections of README.md from public MetaFunctor and BeatArXiv feeds."""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any

FEED_URL = "https://metafunctor.com/feed.json"
WORKS_URL = "https://metafunctor.com/research/publications/works.json"
BEATARXIV_URL = "https://beatarxiv.org/papers.json"
USER_AGENT = "queelius-profile-sync/1.0 (+https://github.com/queelius/queelius)"

DEFAULT_MAX_POSTS = 5
DEFAULT_MAX_WORKS = 5


@dataclass(frozen=True)
class FeedItem:
    date: str
    title: str
    url: str


@dataclass(frozen=True)
class WorkEntry:
    date: str
    title: str
    url: str
    venue: str


@dataclass(frozen=True)
class BeatArXivStats:
    total: int
    families: int
    beaten: int
    open: int
    closed: int


def fetch_json(url: str, timeout: float = 15.0) -> Any:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _clean_md_text(text: str) -> str:
    collapsed = " ".join(text.split())
    return collapsed.replace("[", r"\[").replace("]", r"\]")


def _parse_date(raw: str) -> tuple[tuple[int, int, int], str]:
    """Parse YYYY, YYYY-MM, or YYYY-MM-DD (optionally with time) into (sort_key, display)."""
    text = raw.strip()
    match = re.match(r"^(\d{4})(?:-(\d{2})(?:-(\d{2}))?)?", text)
    if not match:
        raise ValueError(f"Expected ISO date prefix in {raw!r}")
    year = int(match.group(1))
    month = int(match.group(2)) if match.group(2) else 0
    day = int(match.group(3)) if match.group(3) else 0
    if match.group(3):
        display = f"{year:04d}-{month:02d}-{day:02d}"
    elif match.group(2):
        display = f"{year:04d}-{month:02d}"
    else:
        display = f"{year:04d}"
    return (year, month, day), display


def parse_feed_items(payload: dict[str, Any], limit: int = DEFAULT_MAX_POSTS) -> list[FeedItem]:
    raw_items = payload.get("items")
    if not isinstance(raw_items, list):
        raise ValueError("feed.json missing 'items' list")

    keyed: list[tuple[tuple[int, int, int], FeedItem]] = []
    for entry in raw_items:
        if not isinstance(entry, dict):
            continue
        title = entry.get("title")
        url = entry.get("url")
        raw_date = entry.get("date_published") or entry.get("date_modified")
        if not (isinstance(title, str) and isinstance(url, str) and isinstance(raw_date, str)):
            continue
        sort_key, display_date = _parse_date(raw_date)
        keyed.append((sort_key, FeedItem(date=display_date, title=title.strip(), url=url.strip())))

    keyed.sort(key=lambda pair: (pair[0], pair[1].title), reverse=True)
    return [item for _, item in keyed[:limit]]


def parse_works(payload: dict[str, Any], limit: int = DEFAULT_MAX_WORKS) -> list[WorkEntry]:
    raw_works = payload.get("works")
    if not isinstance(raw_works, list):
        raise ValueError("works.json missing 'works' list")

    keyed: list[tuple[tuple[int, int, int], WorkEntry]] = []
    for work in raw_works:
        if not isinstance(work, dict):
            continue
        editions = work.get("editions")
        if not isinstance(editions, list) or not editions:
            continue
        dated_editions: list[tuple[tuple[int, int, int], int, str, dict[str, Any]]] = []
        for idx, ed in enumerate(editions):
            if not isinstance(ed, dict):
                continue
            raw_date = ed.get("date")
            url = ed.get("url")
            if isinstance(raw_date, str) and isinstance(url, str) and url.strip():
                sort_key, display_date = _parse_date(raw_date)
                dated_editions.append((sort_key, idx, display_date, ed))
        if not dated_editions:
            continue
        latest_key, _, latest_date, latest = max(dated_editions, key=lambda item: (item[0], item[1]))
        title = latest.get("title") or work.get("title")
        if not isinstance(title, str) or not title.strip():
            continue
        venue = latest.get("venue")
        venue_str = venue.strip() if isinstance(venue, str) else ""
        keyed.append(
            (
                latest_key,
                WorkEntry(
                    date=latest_date,
                    title=title.strip(),
                    url=latest["url"].strip(),
                    venue=venue_str,
                ),
            )
        )

    keyed.sort(key=lambda pair: (pair[0], pair[1].title), reverse=True)
    return [entry for _, entry in keyed[:limit]]


def parse_beatarxiv_stats(payload: dict[str, Any]) -> BeatArXivStats:
    papers = payload.get("papers")
    families = payload.get("families")
    if not isinstance(papers, list) or not isinstance(families, list):
        raise ValueError("papers.json missing 'papers' or 'families' list")

    counts = Counter(
        p.get("status") for p in papers if isinstance(p, dict) and isinstance(p.get("status"), str)
    )
    return BeatArXivStats(
        total=len(papers),
        families=len(families),
        beaten=counts.get("beaten", 0),
        open=counts.get("open", 0),
        closed=counts.get("closed", 0),
    )


def format_beatarxiv_stats(stats: BeatArXivStats) -> str:
    return (
        f"Currently tracking {stats.total} benchmarks across {stats.families} families "
        f"({stats.beaten} beaten, {stats.open} open, {stats.closed} closed)."
    )


def format_feed_items(items: list[FeedItem]) -> str:
    return "\n".join(
        f"- {item.date}: [{_clean_md_text(item.title)}]({item.url})" for item in items
    )


def format_works(entries: list[WorkEntry]) -> str:
    lines: list[str] = []
    for entry in entries:
        suffix = f" ({_clean_md_text(entry.venue)})" if entry.venue else ""
        lines.append(f"- {entry.date}: [{_clean_md_text(entry.title)}]({entry.url}){suffix}")
    return "\n".join(lines)


def replace_block(content: str, marker: str, replacement: str, *, inline: bool = False) -> str:
    begin = f"<!-- AUTOGEN:{marker} BEGIN -->"
    end = f"<!-- AUTOGEN:{marker} END -->"
    pattern = re.compile(re.escape(begin) + r".*?" + re.escape(end), re.DOTALL)
    if not pattern.search(content):
        raise ValueError(f"Missing marker pair for {marker!r}")
    body = replacement if inline else f"\n{replacement}\n"
    return pattern.sub(lambda _: f"{begin}{body}{end}", content, count=1)


def render_readme(
    readme_text: str,
    *,
    stats: BeatArXivStats,
    posts: list[FeedItem],
    works: list[WorkEntry],
) -> str:
    updated = replace_block(
        readme_text, "beatarxiv-stats", format_beatarxiv_stats(stats), inline=True
    )
    updated = replace_block(updated, "recent-posts", format_feed_items(posts))
    updated = replace_block(updated, "recent-works", format_works(works))
    return updated


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--readme",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "README.md",
        help="Path to README.md",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Exit non-zero if README.md is out of date without writing",
    )
    parser.add_argument("--max-posts", type=int, default=DEFAULT_MAX_POSTS)
    parser.add_argument("--max-works", type=int, default=DEFAULT_MAX_WORKS)
    args = parser.parse_args(argv)

    original = args.readme.read_text(encoding="utf-8")
    stats = parse_beatarxiv_stats(fetch_json(BEATARXIV_URL))
    posts = parse_feed_items(fetch_json(FEED_URL), limit=args.max_posts)
    works = parse_works(fetch_json(WORKS_URL), limit=args.max_works)

    updated = render_readme(original, stats=stats, posts=posts, works=works)
    if updated == original:
        return 0
    if args.check:
        print("README.md is out of date.", file=sys.stderr)
        return 1
    args.readme.write_text(updated, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

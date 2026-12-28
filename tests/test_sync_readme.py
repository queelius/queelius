"""Tests for scripts/sync_readme.py."""

from __future__ import annotations

import unittest

from scripts.sync_readme import (
    BeatArXivStats,
    FeedItem,
    WorkEntry,
    parse_beatarxiv_stats,
    parse_feed_items,
    parse_works,
    render_readme,
)


class SyncReadmeTests(unittest.TestCase):
    def test_parse_feed_items_sorts_newest_first_and_limits(self) -> None:
        payload = {
            "items": [
                {"title": "Older", "url": "https://example.com/1", "date_published": "2026-10-01T00:00:00Z"},
                {"title": "Newest", "url": "https://example.com/2", "date_published": "2026-12-21T00:00:00Z"},
                {"title": "Modified only", "url": "https://example.com/3", "date_modified": "2026-11-15T12:00:00Z"},
                {"title": "Missing date", "url": "https://example.com/4"},
            ]
        }
        items = parse_feed_items(payload, limit=2)
        self.assertEqual(
            items,
            [
                FeedItem(date="2026-12-21", title="Newest", url="https://example.com/2"),
                FeedItem(date="2026-11-15", title="Modified only", url="https://example.com/3"),
            ],
        )

    def test_parse_works_picks_latest_edition_per_work(self) -> None:
        payload = {
            "works": [
                {
                    "title": "Fallback Title",
                    "editions": [
                        {"date": "2026-12-01", "venue": "Zenodo", "url": "https://doi.org/10.5281/zenodo.1"},
                        {
                            "date": "2026-12-06",
                            "venue": "Zenodo",
                            "url": "https://doi.org/10.5281/zenodo.2",
                            "title": "Earlier Same-Day Edition",
                        },
                        {
                            "date": "2026-12-06",
                            "venue": "Zenodo",
                            "url": "https://doi.org/10.5281/zenodo.3",
                            "title": "Latest Edition Title",
                        },
                    ],
                },
                {
                    "title": "Newer Paper",
                    "editions": [
                        {"date": "2026-12-15", "venue": "Research Square", "url": "https://doi.org/10.21203/rs.1"}
                    ],
                },
                {
                    "title": "Year-Only Paper",
                    "editions": [
                        {"date": "2025", "venue": "ICCI", "url": "https://doi.org/10.1000/old"}
                    ],
                },
            ]
        }
        works = parse_works(payload, limit=5)
        self.assertEqual(
            works,
            [
                WorkEntry(
                    date="2026-12-15",
                    title="Newer Paper",
                    url="https://doi.org/10.21203/rs.1",
                    venue="Research Square",
                ),
                WorkEntry(
                    date="2026-12-06",
                    title="Latest Edition Title",
                    url="https://doi.org/10.5281/zenodo.3",
                    venue="Zenodo",
                ),
                WorkEntry(
                    date="2025",
                    title="Year-Only Paper",
                    url="https://doi.org/10.1000/old",
                    venue="ICCI",
                ),
            ],
        )

    def test_parse_beatarxiv_stats_counts_statuses(self) -> None:
        payload = {
            "families": [{"family": "a"}, {"family": "b"}],
            "papers": [
                {"status": "beaten"},
                {"status": "open"},
                {"status": "open"},
                {"status": "closed"},
            ],
        }
        self.assertEqual(
            parse_beatarxiv_stats(payload),
            BeatArXivStats(total=4, families=2, beaten=1, open=2, closed=1),
        )

    def test_render_readme_updates_markers_and_escapes_brackets(self) -> None:
        template = (
            "Intro <!-- AUTOGEN:beatarxiv-stats BEGIN -->old<!-- AUTOGEN:beatarxiv-stats END -->\n"
            "<!-- AUTOGEN:recent-posts BEGIN -->\nold\n<!-- AUTOGEN:recent-posts END -->\n"
            "<!-- AUTOGEN:recent-works BEGIN -->\nold\n<!-- AUTOGEN:recent-works END -->\n"
        )
        rendered = render_readme(
            template,
            stats=BeatArXivStats(total=10, families=4, beaten=3, open=6, closed=1),
            posts=[FeedItem(date="2026-12-21", title="Post [v2]", url="https://example.com/p")],
            works=[
                WorkEntry(
                    date="2026-12-15",
                    title="Paper [draft]",
                    url="https://doi.org/10.1/x",
                    venue="Zenodo",
                )
            ],
        )
        self.assertIn("10 benchmarks across 4 families (3 beaten, 6 open, 1 closed).", rendered)
        self.assertIn(r"- 2026-12-21: [Post \[v2\]](https://example.com/p)", rendered)
        self.assertIn(r"- 2026-12-15: [Paper \[draft\]](https://doi.org/10.1/x) (Zenodo)", rendered)

    def test_render_readme_fails_if_marker_missing(self) -> None:
        with self.assertRaises(ValueError):
            render_readme(
                "no markers here",
                stats=BeatArXivStats(total=0, families=0, beaten=0, open=0, closed=0),
                posts=[],
                works=[],
            )


if __name__ == "__main__":
    unittest.main()

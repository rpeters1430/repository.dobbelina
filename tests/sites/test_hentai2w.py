"""Tests for hentai2w site implementation (Inertia.js JSON)."""

import json

from resources.lib.sites import hentai2w
from tests.utils.site_harness import SiteRecorder


def _inertia_page(component, props):
    payload = json.dumps({"component": component, "props": props})
    return f'<html><body><script id="app" type="application/json" data-page="app">{payload}</script></body></html>'


def test_hentai2w_main(monkeypatch):
    listing_html = _inertia_page("browse", {"series": {"data": [], "next_page_url": None}})
    rec = SiteRecorder(monkeypatch, hentai2w, {})
    monkeypatch.setattr(hentai2w.utils, "getHtml", lambda u, *a, **kw: listing_html)

    hentai2w.Main()

    cats = rec.dirs_for("Categories")
    assert cats[0]["url"] == "https://hentai2w.com/browse"
    assert rec.dirs_for("Search")[0]["url"] == "https://hentai2w.com/browse?q="


def test_hentai2w_list(monkeypatch):
    listing_html = _inertia_page(
        "browse",
        {
            "series": {
                "data": [
                    {
                        "title": "Sample Hentai",
                        "slug": "sample-hentai",
                        "cover_url": "https://hentai2w.com/storage/covers/1.webp",
                    }
                ],
                "next_page_url": "https://hentai2w.com/browse?page=2",
            }
        },
    )
    rec = SiteRecorder(monkeypatch, hentai2w, {})
    monkeypatch.setattr(hentai2w.utils, "getHtml", lambda u, *a, **kw: listing_html)

    hentai2w.List("https://hentai2w.com/browse")

    assert len(rec.videos) == 1
    first = rec.videos[0]
    assert first["name"] == "Sample Hentai"
    assert first["url"] == "https://hentai2w.com/series/sample-hentai"
    assert first["icon"] == "https://hentai2w.com/storage/covers/1.webp"
    assert rec.next_page == "https://hentai2w.com/browse?page=2"


def test_hentai2w_categories(monkeypatch):
    cat_html = _inertia_page(
        "browse",
        {
            "tagGroups": {
                "genre": [
                    {"name": "3D", "slug": "3d"},
                    {"name": "Milf", "slug": "milf"},
                ]
            }
        },
    )
    rec = SiteRecorder(monkeypatch, hentai2w, {})
    monkeypatch.setattr(hentai2w.utils, "getHtml", lambda u, *a, **kw: cat_html)

    hentai2w.Categories("https://hentai2w.com/browse")

    cats = rec.dirs_for("List")
    assert [c["name"] for c in cats] == ["3D", "Milf"]
    assert cats[0]["url"] == "https://hentai2w.com/browse?tags=3d"


def test_hentai2w_playvid(monkeypatch):
    series_html = _inertia_page("series", {"episodes": [{"id": 4790, "number": 1}]})
    watch_html = _inertia_page("watch", {"playlist": "https://hentai2w.com/stream/4790/master.m3u8"})
    rec = SiteRecorder(monkeypatch, hentai2w, {})
    monkeypatch.setattr(
        hentai2w.utils,
        "getHtml",
        lambda u, *a, **kw: watch_html if "/watch/4790" in u else series_html,
    )

    hentai2w.Playvid("https://hentai2w.com/series/sample-hentai", "Sample")

    assert rec.played == [
        (
            "play_from_direct_link",
            "https://hentai2w.com/stream/4790/master.m3u8|Referer=https://hentai2w.com/",
        )
    ]
    assert not rec.notifications


def test_hentai2w_playvid_without_source_notifies(monkeypatch):
    rec = SiteRecorder(monkeypatch, hentai2w, {})

    hentai2w.Playvid("https://hentai2w.com/series/sample-1", "Sample")

    assert rec.played == []
    assert rec.notifications


def test_hentai2w_search(monkeypatch):
    seen = []
    rec = SiteRecorder(monkeypatch, hentai2w, {})

    def fake_get_html(url, *a, **kw):
        seen.append(url)
        return _inertia_page("browse", {"series": {"data": [], "next_page_url": None}})

    monkeypatch.setattr(hentai2w.utils, "getHtml", fake_get_html)

    hentai2w.Search("https://hentai2w.com/browse?q=", "teacher")

    assert seen[0] == "https://hentai2w.com/browse?q=teacher"

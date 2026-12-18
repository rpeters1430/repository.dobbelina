"""Tests for AbsoluPorn BeautifulSoup migration."""

from pathlib import Path
import importlib

absoluporn = importlib.import_module("resources.lib.sites.absoluporn")


FIXTURE_DIR = Path(__file__).resolve().parents[1] / "fixtures" / "sites" / "absoluporn"


def load_fixture(name: str) -> str:
    return (FIXTURE_DIR / name).read_text(encoding="utf-8")


def test_list_parses_videos_and_next_page(monkeypatch):
    html = load_fixture("listing.html")
    downloads = []
    dirs = []

    monkeypatch.setattr(absoluporn.utils, "getHtml", lambda url, ref="": html)
    monkeypatch.setattr(
        absoluporn.site,
        "add_download_link",
        lambda name, url, mode, iconimage, desc="", **kwargs: downloads.append(
            {
                "name": name,
                "url": url,
                "duration": kwargs.get("duration"),
                "quality": kwargs.get("quality"),
            }
        ),
    )
    monkeypatch.setattr(
        absoluporn.site,
        "add_dir",
        lambda name, url, mode, iconimage=None, **kwargs: dirs.append(
            {"name": name, "url": url}
        ),
    )
    monkeypatch.setattr(absoluporn.utils, "eod", lambda: None)

    absoluporn.List("http://www.absoluporn.com/en/wall-date-1.html")

    assert len(downloads) == 2
    assert downloads[0]["name"] == "Alpha Clip"
    assert downloads[0]["duration"] == "05:55"
    assert downloads[0]["quality"] == "FULLHD"
    assert downloads[1]["quality"] == "HD"
    assert any(d["name"] == "Next Page" for d in dirs)


def test_cat_parses_categories(monkeypatch):
    html = load_fixture("categories.html")
    dirs = []

    monkeypatch.setattr(absoluporn.utils, "getHtml", lambda url, ref="": html)
    monkeypatch.setattr(
        absoluporn.site,
        "add_dir",
        lambda name, url, mode, iconimage=None, **kwargs: dirs.append(
            {"name": name, "url": url}
        ),
    )
    monkeypatch.setattr(absoluporn.utils, "eod", lambda: None)

    absoluporn.Cat("http://www.absoluporn.com/en")

    assert len(dirs) == 2
    assert "Category One" in dirs[0]["name"]
    assert dirs[0]["url"].endswith("/wall-cat1/")


def test_playvid_parses_source_with_type_before_src(monkeypatch):
    html = """
    <video id="mon-lecteur-video" controls="controls">
        <source type="video/mp4" src="https://cdn.example.com/video/12345.mp4" />
    </video>
    """
    played = []

    class DummyVP:
        class DummyProgress:
            def update(self, *a, **k):
                pass

            def close(self):
                pass

        def __init__(self, name, download=None):
            self.progress = self.DummyProgress()

        def play_from_direct_link(self, url):
            played.append(url)

    monkeypatch.setattr(absoluporn.utils, "getHtml", lambda url, ref="": html)
    monkeypatch.setattr(absoluporn.utils, "VideoPlayer", DummyVP)

    absoluporn.Playvid("https://www.absoluporn.com/en/video7-12345.html", "Test")

    assert played == ["https://cdn.example.com/video/12345.mp4"]



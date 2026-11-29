"""Tests for MrSexe BeautifulSoup migration."""

from pathlib import Path

from resources.lib.sites import mrsexe


FIXTURE_DIR = Path(__file__).resolve().parents[1] / "fixtures" / "sites" / "mrsexe"


def load_fixture(name: str) -> str:
    return (FIXTURE_DIR / name).read_text(encoding="utf-8")


def test_list_parses_videos_and_next(monkeypatch):
    html = load_fixture("listing.html")
    downloads = []
    dirs = []

    monkeypatch.setattr(mrsexe.utils, "getHtml", lambda url, ref="": html)

    def fake_add_download_link(name, url, mode, iconimage, desc="", **kwargs):
        downloads.append(
            {
                "name": name,
                "url": url,
                "mode": mode,
                "img": iconimage,
                "duration": kwargs.get("duration"),
                "quality": kwargs.get("quality"),
            }
        )

    def fake_add_dir(name, url, mode, iconimage=None, **kwargs):
        dirs.append({"name": name, "url": url, "mode": mode})

    monkeypatch.setattr(mrsexe.site, "add_download_link", fake_add_download_link)
    monkeypatch.setattr(mrsexe.site, "add_dir", fake_add_dir)

    mrsexe.List("https://www.mrsexe.com/")

    assert len(downloads) == 2
    assert downloads[0]["name"] == "Video One"
    assert downloads[0]["quality"] == "hd"
    assert downloads[1]["duration"] == "05:00"
    assert any(d["mode"] == "List" for d in dirs)


def test_playvid_uses_clic_and_plays(monkeypatch):
    video_page = load_fixture("video_page.html")
    clic_page = load_fixture("clic_page.html")
    play_calls = []

    def fake_get_html(url, ref=None, hdr=None):
        if "clic.php" in url:
            return clic_page
        return video_page

    monkeypatch.setattr(mrsexe.utils, "getHtml", fake_get_html)
    monkeypatch.setattr(
        mrsexe.utils,
        "playvid",
        lambda url, name, download=None: play_calls.append((url, name, download)),
    )

    mrsexe.Playvid("https://www.mrsexe.com/video-1", "Sample Video")

    assert play_calls
    assert play_calls[0][0].endswith("video.mp4")


def test_list_skips_sidebar_models_and_reads_caption(monkeypatch):
    html = """
    <ul class="thumb-list"><li><div class="thumbnail">
      <a href="/fille/310/charlotte.html"><img src="//i/c.jpg"><h5>Charlotte</h5></a></div></li></ul>
    <ul class="thumb-list"><li class="hd"><a class="thumbnail" href="/videos/streaming/a-1.html">
      <figure><img src="//i/1.jpg"><figcaption><span class="duration">35 min</span>
      Un couple</figcaption></figure></a></li></ul>
    <li class="arrow unavailable"><a href="/">prev</a></li>
    <li class="arrow"><a href="/videos/page1.html">suivant</a></li>
    """
    videos, dirs = [], []
    monkeypatch.setattr(mrsexe.utils, "getHtml", lambda url, ref="": html)
    monkeypatch.setattr(mrsexe.utils, "eod", lambda: None)
    monkeypatch.setattr(
        mrsexe.site, "add_download_link", lambda *a, **k: videos.append(a[:2])
    )
    monkeypatch.setattr(mrsexe.site, "add_dir", lambda *a, **k: dirs.append(a[1]))

    mrsexe.List(mrsexe.site.url)

    assert videos == [("Un couple", mrsexe.site.url + "videos/streaming/a-1.html")]
    assert dirs == [mrsexe.site.url + "videos/page1.html"]

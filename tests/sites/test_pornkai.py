
import pytest
from pathlib import Path
from unittest.mock import patch
from resources.lib.sites import pornkai

@pytest.fixture
def site_spec_fixture():
    with patch('resources.lib.adultsite.AdultSite.add_dir'), \
         patch('resources.lib.adultsite.AdultSite.add_download_link') as mock_add_download_link, \
         patch('resources.lib.utils.getHtml') as mock_get_html:

        yield pornkai, mock_add_download_link, mock_get_html

def test_list_videos(site_spec_fixture):
    """
    Tests if the List function correctly parses a video listing page.
    """
    site_spec, mock_add_download_link, mock_get_html = site_spec_fixture
    
    # Load the test fixture
    fixture_path = Path(__file__).parent.parent / 'fixtures/sites/pornkai_search_live.html'
    with open(fixture_path, 'r', encoding='utf-8') as f:
        mock_get_html.return_value = f.read()

    # Call the function to be tested
    site_spec.List("https://pornkai.com/videos?q=sex")

    # Assert that add_download_link was called
    assert mock_add_download_link.called

    # Check the first call to add_download_link
    first_call_args = mock_add_download_link.call_args_list[0][0]
    
    # Title
    assert "Lovely babe fucked in missionary position" in first_call_args[0]
    # URL
    assert "/view?key=xv29201765" in first_call_args[1]
    # Image
    assert "https://thumb-cdn77.others-cdn.com" in first_call_args[3]


def test_playvid(site_spec_fixture):
    """
    Tests if the Playvid function correctly finds the video URL.
    """
    site_spec, _, mock_get_html = site_spec_fixture
    
    # Load the test fixture
    fixture_path = Path(__file__).parent.parent / 'fixtures/sites/pornkai_video_page_live.html'
    with open(fixture_path, 'r', encoding='utf-8') as f:
        mock_get_html.return_value = f.read()

    with patch('resources.lib.utils.VideoPlayer') as mock_vp_class:
        mock_vp_instance = mock_vp_class.return_value
        site_spec.Playvid("https://pornkai.com/view?key=xv29201765", "Test Video")
        
        # Assert that play_from_link_to_resolve was called with the correct URL
        # We need to find if it was called
        mock_vp_instance.play_from_link_to_resolve.assert_called_once_with('https://www.xvideos.com/embedframe/hbdvopo7d13')


def test_list_parses_json_listing_and_adds_next_page(monkeypatch):
    payload = (
        Path(__file__).parent.parent / "fixtures" / "pornkai" / "list_response.json"
    ).read_text(encoding="utf-8")
    downloads = []
    dirs = []

    monkeypatch.setattr(pornkai.utils, "getHtml", lambda url, referer=None: payload)
    monkeypatch.setattr(
        pornkai.site,
        "add_download_link",
        lambda name, url, mode, iconimage, *args, **kwargs: downloads.append(
            {"name": name, "url": url, "icon": iconimage, "duration": kwargs.get("duration", "")}
        ),
    )
    monkeypatch.setattr(
        pornkai.site,
        "add_dir",
        lambda name, url, mode, *args, **kwargs: dirs.append({"name": name, "url": url}),
    )
    monkeypatch.setattr(pornkai.utils, "eod", lambda *args, **kwargs: None)

    pornkai.List("https://pornkai.com/videos?sort=new&page=2")

    assert len(downloads) == 2
    assert downloads[0]["name"] == "Video One"
    assert downloads[0]["duration"] == "12:34"
    assert downloads[1]["name"] == "Video Two"
    assert downloads[1]["icon"] == "https://cdn.example.com/thumb2.jpg"
    assert dirs == [
        {
            "name": "Next Page (4/5)",
            "url": "https://pornkai.com/videos?sort=new&page=3",
        }
    ]


def test_list_disambiguates_duplicate_titles(monkeypatch):
    """List() disambiguates multiple videos sharing identical titles."""
    downloads = []
    sample_html = """
    <html><body>
        <div class="thumbnail">
            <a class="thumbnail_link" href="/view?key=key1"></a>
            <a class="thumbnail_title">Shared Video Title</a>
        </div>
        <div class="thumbnail">
            <a class="thumbnail_link" href="/view?key=key2"></a>
            <a class="thumbnail_title">Shared Video Title</a>
        </div>
    </body></html>
    """
    monkeypatch.setattr(pornkai.utils, "getHtml", lambda url, referer=None: sample_html)
    monkeypatch.setattr(
        pornkai.site,
        "add_download_link",
        lambda name, url, mode, iconimage, *args, **kwargs: downloads.append({"name": name, "url": url}),
    )
    monkeypatch.setattr(pornkai.utils, "eod", lambda *args, **kwargs: None)

    pornkai.List("https://pornkai.com/videos?q=test")

    assert len(downloads) == 2
    assert downloads[0]["name"] == "Shared Video Title"
    assert downloads[1]["name"] == "Shared Video Title (2)"




INTERSTITIAL = (
    '<!doctype html><script>document.cookie="hc=1;path=/;max-age=86400";'
    'if(document.cookie.indexOf("hc=1")>=0)location.reload();</script>'
)


def test_list_retries_past_cookie_interstitial(monkeypatch):
    listing = (
        '<div class="thumbnail"><a class="thumbnail_link" href="/view?key=1"></a>'
        '<a class="thumbnail_title">One</a><img src="//x/1.jpg"></div>'
    )
    cookies, videos = [], []
    headers_before = dict(pornkai.utils.base_hdrs)

    def fake_get_html(url, referer=None, headers=None):
        cookies.append((headers or {}).get("Cookie"))
        return listing if cookies[-1] == "hc=1" else INTERSTITIAL

    monkeypatch.setattr(pornkai.utils, "getHtml", fake_get_html)
    monkeypatch.setattr(pornkai.utils, "eod", lambda: None)
    monkeypatch.setattr(pornkai.site, "add_dir", lambda *a, **k: None)
    monkeypatch.setattr(
        pornkai.site, "add_download_link", lambda *a, **k: videos.append(a[0])
    )

    pornkai.List("https://pornkai.com/videos?q=porn&sort=new&page=1")

    assert cookies == [None, "hc=1"]
    assert videos == ["One"]
    # The shared header dict must not pick up the cookie.
    assert pornkai.utils.base_hdrs == headers_before

"""
Cumination
Copyright (C) 2026 Team Cumination

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.
"""

from __future__ import annotations

import re

from six.moves import urllib_parse

from resources.lib import utils
from resources.lib.adultsite import AdultSite

site = AdultSite(
    "viralxxxporn",
    "[COLOR hotpink]ViralXXXPorn[/COLOR]",
    "https://viralxxxporn.com/",
    "viralxxxporn.png",
    category="Video Tubes",
    is_new=True,
)


def _absolute_url(url):
    if not url:
        return ""
    return urllib_parse.urljoin(site.url, url)


def _clean_title(value):
    title = utils.cleantext(value or "")
    return title.strip()


def _extract_thumb(img):
    if not img:
        return ""
    for attr in ("data-original", "data-webp", "data-src", "src"):
        val = img.get(attr)
        if val and not val.startswith("data:") and not val.endswith(".mp4"):
            # Sized screenshots (e.g. 800x450/1.jpg) are WebP data served as
            # image/jpeg, which Kodi cannot decode; preview.jpg is a real JPEG.
            return re.sub(r"/\d+x\d+/\d+\.jpg(?=$|[?#])", "/preview.jpg", _absolute_url(val))
    return ""


@site.register(default_mode=True)
def Main():
    site.add_dir("[COLOR hotpink]Latest Videos[/COLOR]", site.url + "latest-updates/", "List", site.img_cat)
    site.add_dir("[COLOR hotpink]Top Rated[/COLOR]", site.url + "top-rated/", "List", site.img_cat)
    site.add_dir("[COLOR hotpink]Most Popular[/COLOR]", site.url + "most-popular/", "List", site.img_cat)
    site.add_dir("[COLOR hotpink]Categories[/COLOR]", site.url + "categories/", "Categories", site.img_cat)
    site.add_dir("[COLOR hotpink]Models[/COLOR]", site.url + "models/", "Models", site.img_cat)
    site.add_dir("[COLOR hotpink]Search[/COLOR]", site.url + "search/", "Search", site.img_search)
    List(site.url)


def _find_next_page(soup):
    next_page = soup.select_one("a.vx-next[href], .pagination a.next[href], .pagination li.next a[href]")
    if next_page:
        return next_page
    for a_tag in soup.select(".pagination a[href], .vx-pagination-list a[href]"):
        if "next" in utils.safe_get_text(a_tag).lower():
            return a_tag
    return None


def _select_video_container(soup, next_page):
    if next_page:
        block_id = utils.safe_get_attr(next_page, "data-block-id")
        if block_id:
            block = soup.select_one("#" + block_id)
            if block:
                return block
    for selector in (
        "#list_videos_latest_videos_list",
        "#list_videos_common_videos_list",
        "#list_videos_videos_list_search_result",
        "#list_videos_most_recent_videos",
    ):
        block = soup.select_one(selector)
        if block:
            return block
    return soup


def _build_next_url(url, next_page):
    if not next_page:
        return ""
    href = utils.safe_get_attr(next_page, "href")
    if href.startswith("#"):
        block_id = utils.safe_get_attr(next_page, "data-block-id")
        params_raw = utils.safe_get_attr(next_page, "data-parameters")
        if block_id and params_raw:
            query = {"mode": "async", "function": "get_block", "block_id": block_id}
            for part in params_raw.split(";"):
                if ":" not in part:
                    continue
                key, val = part.split(":", 1)
                if not key or not val:
                    continue
                for subkey in key.split("+"):
                    if subkey:
                        query[subkey] = val
            base_url = url.split("?", 1)[0]
            return "{}?{}".format(base_url, urllib_parse.urlencode(query))
        return ""
    next_url = _absolute_url(href)
    if next_url and next_url != url and next_url != "#":
        return next_url
    return ""


@site.register()
def List(url):
    html = utils.getHtml(url, site.url)
    if not html:
        utils.eod()
        return

    soup = utils.parse_html(html)
    next_page = _find_next_page(soup)
    container = _select_video_container(soup, next_page)
    seen = set()
    for item in container.select("a.vx-media, .item, .video-item, .box"):
        if container is soup and item.find_parent(
            lambda tag: tag.get("id") == "list_videos_videos_watched_right_now"
            or "vx-slider-trending" in (tag.get("class") or [])
        ):
            continue
        a = item if (item.name == "a" and "/video/" in item.get("href", "")) else item.select_one("a.vx-media, a[href*='/video/']")
        if not a:
            continue

        video_url = _absolute_url(utils.safe_get_attr(a, "href"))
        if not video_url or "/video/" not in video_url or video_url in seen:
            continue
        seen.add(video_url)

        img = a.select_one("img") or item.select_one("img")
        thumb = _extract_thumb(img)
        title = (
            _clean_title(utils.safe_get_attr(a, "title"))
            or _clean_title(utils.safe_get_attr(img, "alt"))
            or _clean_title(utils.safe_get_text(item.select_one(".title, .vx-title")))
            or _clean_title(utils.safe_get_text(a))
        )
        duration = utils.safe_get_text(item.select_one(".duration, .vx-duration, .time"))
        duration = duration.replace("\n", " ").strip()

        if title:
            site.add_download_link(
                title, video_url, "Playvid", thumb, title, duration=duration
            )

    next_url = _build_next_url(url, next_page)
    if next_url:
        site.add_dir("Next Page", next_url, "List", site.img_next)

    utils.eod()


_LANG_PREFIXES = ("/de/", "/fr/", "/es/", "/it/", "/pt/", "/ru/", "/zh/")


def _extract_dir_title(item):
    title = _clean_title(utils.safe_get_attr(item, "title"))
    if title:
        return title
    spans = item.select("span")
    if spans:
        return _clean_title(spans[0].get_text(strip=True))
    return _clean_title(item.get_text(strip=True))


def _is_valid_section_url(target_url, section, seen):
    section_token = "/{}/".format(section)
    root_url = "{}/{}".format(site.url.rstrip("/"), section)
    return (
        bool(target_url)
        and section_token in target_url
        and target_url.rstrip("/") != root_url
        and not any(lang in target_url for lang in _LANG_PREFIXES)
        and target_url not in seen
    )


def _add_directory_entries(soup, section, fallback_selector):
    seen = set()
    for card in soup.select(".vx-card-gallery"):
        a = card.select_one("a.vx-name, a[href*='/{}/']".format(section))
        if not a:
            continue
        target_url = _absolute_url(utils.safe_get_attr(a, "href"))
        if not _is_valid_section_url(target_url, section, seen):
            continue
        seen.add(target_url)
        thumb = _extract_thumb(card.select_one(".vx-gallery img, img"))
        title = _extract_dir_title(a)
        if title:
            site.add_dir(title, target_url, "List", thumb or site.img_cat)

    for item in soup.select(fallback_selector):
        target_url = _absolute_url(utils.safe_get_attr(item, "href"))
        if not _is_valid_section_url(target_url, section, seen):
            continue
        seen.add(target_url)
        thumb = _extract_thumb(item.select_one("img"))
        title = _extract_dir_title(item)
        if title:
            site.add_dir(title, target_url, "List", thumb or site.img_cat)


@site.register()
def Categories(url):
    html = utils.getHtml(url, site.url)
    if not html:
        utils.eod()
        return

    soup = utils.parse_html(html)
    _add_directory_entries(
        soup,
        "categories",
        "ul.categories-list li a, a.vx-link, .item a, a[href*='/categories/']",
    )

    next_page = soup.select_one("a.vx-next[href], .pagination a.next[href], .pagination li.next a[href]")
    if next_page:
        next_url = _absolute_url(utils.safe_get_attr(next_page, "href"))
        if next_url and next_url != url and next_url != "#":
            site.add_dir("Next Page", next_url, "Categories", site.img_next)

    utils.eod()


@site.register()
def Models(url):
    html = utils.getHtml(url, site.url)
    if not html:
        utils.eod()
        return

    soup = utils.parse_html(html)
    _add_directory_entries(
        soup,
        "models",
        "ul.models-list li a, a[href*='/models/'], .item a",
    )

    next_page = soup.select_one("a.vx-next[href], .pagination a.next[href], .pagination li.next a[href]")
    if next_page:
        next_url = _absolute_url(utils.safe_get_attr(next_page, "href"))
        if next_url and next_url != url and next_url != "#":
            site.add_dir("Next Page", next_url, "Models", site.img_next)

    utils.eod()


@site.register()
def Search(url, keyword=None):
    if not keyword:
        site.search_dir(url, "Search")
        return
    search_url = site.url + "search/" + urllib_parse.quote_plus(keyword) + "/"
    List(search_url)


@site.register()
def Playvid(url, name, download=None):
    vp = utils.VideoPlayer(name, download)
    html = utils.getHtml(url, site.url)
    if not html:
        vp.play_from_link_to_resolve(url)
        return

    vp.play_from_kt_player(html, url, follow_redirects=True)

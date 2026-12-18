"""
Cumination
Copyright (C) 2026 Team Cumination

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <http://www.gnu.org/licenses/>.
"""

import json
from urllib.parse import quote_plus, urljoin

from resources.lib import utils
from resources.lib.adultsite import AdultSite

site = AdultSite(
    "hentai2w",
    "[COLOR hotpink]Hentai2W[/COLOR]",
    "https://hentai2w.com/",
    "hentai2w.png",
    "hentai2w",
    category="Hentai & Anime",
)


def _extract_inertia_props(html):
    """Extract Inertia.js props dict from <script data-page="app">."""
    soup = utils.parse_html(html)
    script = soup.select_one("script[data-page]") if soup else None
    if not script or not script.string:
        return {}
    try:
        return json.loads(script.string).get("props", {})
    except Exception:
        return {}


@site.register(default_mode=True)
def Main():
    site.add_dir(
        "[COLOR hotpink]Categories[/COLOR]",
        site.url + "browse",
        "Categories",
        site.img_cat,
    )
    site.add_dir(
        "[COLOR hotpink]Most Viewed[/COLOR]",
        site.url + "browse?sort=popular",
        "List",
        site.img_cat,
    )
    site.add_dir(
        "[COLOR hotpink]Top Rated[/COLOR]",
        site.url + "browse?sort=rated",
        "List",
        site.img_cat,
    )
    site.add_dir(
        "[COLOR hotpink]Search[/COLOR]",
        site.url + "browse?q=",
        "Search",
        site.img_search,
    )
    List(site.url + "browse")
    utils.eod()


@site.register()
def List(url):
    listhtml = utils.getHtml(url, site.url)
    props = _extract_inertia_props(listhtml)
    series = props.get("series", {})

    for item in series.get("data", []):
        title = utils.cleantext(item.get("title", ""))
        slug = item.get("slug", "")
        if not title or not slug:
            continue
        series_url = urljoin(site.url, "series/" + slug)
        thumb = item.get("cover_url") or ""
        site.add_download_link(title, series_url, "Playvid", thumb, title)

    next_url = series.get("next_page_url")
    if next_url:
        site.add_dir("Next Page", urljoin(url, next_url), "List", site.img_next)
    utils.eod()


@site.register()
def Categories(url):
    html = utils.getHtml(url, site.url)
    props = _extract_inertia_props(html)
    genres = props.get("tagGroups", {}).get("genre", [])

    for genre in genres:
        title = utils.cleantext(genre.get("name", ""))
        slug = genre.get("slug", "")
        if not title or not slug:
            continue
        site.add_dir(
            title,
            urljoin(site.url, "browse?tags=" + quote_plus(slug)),
            "List",
            site.img_cat,
        )

    utils.eod()


@site.register()
def Playvid(url, name, download=None):
    vp = utils.VideoPlayer(name, download)
    vp.progress.update(25, "[CR]Loading video page[CR]")

    vpage = utils.getHtml(url, site.url)
    props = _extract_inertia_props(vpage)
    playlist = props.get("playlist")

    if not playlist:
        episodes = props.get("episodes") or []
        if episodes:
            ep_id = episodes[0].get("id")
            if ep_id:
                ep_html = utils.getHtml(
                    urljoin(site.url, "watch/{}".format(ep_id)), url
                )
                playlist = _extract_inertia_props(ep_html).get("playlist")

    if playlist:
        vp.progress.update(75, "[CR]Playing video[CR]")
        vp.play_from_direct_link(
            "{}|Referer={}".format(urljoin(url, playlist), site.url)
        )
    else:
        vp.progress.close()
        utils.notify("No playable stream found", "Hentai2W")


@site.register()
def Search(url, keyword=None):
    if not keyword:
        site.search_dir(url, "Search")
    else:
        if "{0}" in url:
            search_url = url.format(quote_plus(keyword))
        else:
            search_url = url + quote_plus(keyword)
        List(search_url)

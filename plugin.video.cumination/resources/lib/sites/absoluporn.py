"""
Cumination
Copyright (C) 2016 Whitecream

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

import re
import hashlib
import xbmcplugin
from resources.lib import utils
from resources.lib.adultsite import AdultSite
from six.moves import urllib_parse

site = AdultSite(
    "absoluporn",
    "[COLOR hotpink]AbsoluPorn[/COLOR]",
    "http://www.absoluporn.com/en",
    "absoluporn.png",
    "absoluporn",
    category="Video Tubes",
)


@site.register(default_mode=True)
def Main():
    site.add_dir(
        "[COLOR hotpink]Top Rated[/COLOR]",
        "{0}/wall-note-1.html".format(site.url),
        "List",
        "",
        "",
    )
    site.add_dir(
        "[COLOR hotpink]Most Viewed[/COLOR]",
        "{0}/wall-main-1.html".format(site.url),
        "List",
        "",
        "",
    )
    site.add_dir(
        "[COLOR hotpink]Longest[/COLOR]",
        "{0}/wall-time-1.html".format(site.url),
        "List",
        "",
        "",
    )
    site.add_dir("[COLOR hotpink]Categories[/COLOR]", site.url, "Cat", site.img_cat)
    site.add_dir(
        "[COLOR hotpink]Search[/COLOR]",
        "{0}/search-".format(site.url),
        "Search",
        site.img_search,
    )
    List("{0}/wall-date-1.html".format(site.url))


@site.register()
def List(url):
    listhtml = utils.getHtml(url, "")
    soup = utils.parse_html(listhtml)
    if not soup:
        utils.eod()
        return

    for item in soup.select(".thumb-main, .thumb-block, .thumb-main-titre"):
        link = item.select_one(".thumb-main-titre a[href], a[href][title]") or item.select_one("a[href]") or item.find_parent("a")
        if not link:
            continue

        videourl = utils.safe_get_attr(link, "href", default="")
        if videourl.startswith(".."):
            videourl = videourl[2:]
        videopage = urllib_parse.urljoin(site.url[:-3], videourl)
        videopage = videopage.replace(" ", "%20")

        name = utils.cleantext(utils.safe_get_attr(link, "title", default=utils.safe_get_text(link)))
        if not name:
            continue

        # Look for img inside item or link
        img_tag = item.select_one("img") or link.select_one("img")
        img = utils.get_thumbnail(img_tag)
        if img:
            if img.startswith("//"):
                img = "https:" + img
            elif img.startswith("/"):
                img = urllib_parse.urljoin(site.url, img)

        info = item.select_one(".thumb-info")
        info_text = utils.safe_get_text(info, default="").lower()
        if "hd" in info_text:
            hd = "FULLHD" if "full" in info_text else "HD"
        else:
            hd = ""

        duration_elem = item.select_one(".time")
        duration = utils.safe_get_text(duration_elem, default="")

        site.add_download_link(
            name, videopage, "Playvid", img, name, duration=duration, quality=hd
        )

    next_link = soup.select_one("span.text16 + a[href]")
    if next_link:
        nextp = utils.safe_get_attr(next_link, "href", default="")
        if nextp.startswith(".."):
            nextp = nextp[2:]
        if nextp:
            nextp = nextp.replace(" ", "%20")
            site.add_dir("Next Page", site.url[:-3] + nextp, "List", site.img_next)

    utils.eod()


@site.register()
def Playvid(url, name, download=None):
    vp = utils.VideoPlayer(name, download)
    vp.progress.update(25, "[CR]Loading video page[CR]")
    videopage = utils.getHtml(url, "")
    if not videopage:
        vp.progress.close()
        return

    soup = utils.parse_html(videopage)
    source = soup.select_one("video source[src], source[src]") if soup else None
    videourl = utils.safe_get_attr(source, "src", default="") if source else ""
    if not videourl:
        r = re.compile(r'<source\b[^>]*?\bsrc="([^"]+)"', re.DOTALL | re.IGNORECASE).search(
            videopage
        )
        if r:
            videourl = r.group(1)

    if not videourl:
        servervideo = re.compile("servervideo = '([^']+)'", re.DOTALL | re.IGNORECASE).search(videopage)
        vpath = re.compile("path = '([^']+)'", re.DOTALL | re.IGNORECASE).search(videopage)
        repp_match = re.compile(r"repp = (codage\()*'([^']+)'", re.DOTALL | re.IGNORECASE).search(videopage)
        filee = re.compile("filee = '([^']+)'", re.DOTALL | re.IGNORECASE).search(videopage)
        if not (servervideo and vpath and repp_match and filee):
            vp.progress.close()
            utils.notify("Oh oh", "No video found")
            return
        coda, repp = repp_match.groups()
        if coda:
            repp = hashlib.md5(repp.encode("utf-8")).hexdigest()
        videourl = servervideo.group(1) + vpath.group(1) + repp + filee.group(1)

    vp.play_from_direct_link(videourl)


@site.register()
def Cat(url):
    cathtml = utils.getHtml(url, "")
    soup = utils.parse_html(cathtml)
    if not soup:
        utils.eod()
        return

    # Find categories and tags which are typically links with class 'link1b'
    # and href starting with '../en/wall-'
    cat_links = soup.select('a.link1b[href*="wall-"]')
    if not cat_links:
        # Fallback to broader search if class changed
        cat_links = soup.select('a[href*="/wall-"]')

    for link in cat_links:
        caturl = utils.safe_get_attr(link, "href", default="")
        if "wall-main" in caturl or "wall-date" in caturl or "wall-note" in caturl or "wall-time" in caturl:
            continue # Skip main sorting walls
            
        if caturl.startswith(".."):
            caturl = caturl[2:]
        catpage = site.url[:-3] + caturl

        name = utils.cleantext(utils.safe_get_text(link, default=""))
        if not name or len(name) < 2:
            continue

        items = ""
        # The count is often in parentheses after the link or in the next text node
        next_sibling = link.next_sibling
        if next_sibling and isinstance(next_sibling, str):
            count_match = re.search(r'\((\d+)\)', next_sibling)
            if count_match:
                items = count_match.group(1)

        label = name + " [COLOR deeppink]" + items + "[/COLOR]" if items else name
        site.add_dir(label, catpage, "List", "")
    
    xbmcplugin.addSortMethod(utils.addon_handle, xbmcplugin.SORT_METHOD_TITLE)
    utils.eod()


@site.register()
def Search(url, keyword=None):
    searchUrl = url
    if not keyword:
        site.search_dir(url, "Search")
    else:
        title = keyword.replace(" ", "%20")
        searchUrl = searchUrl + title + "-1.html"
        List(searchUrl)

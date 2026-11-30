# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 164` | `WARN 1` | `FAIL 42` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 170` | `WARN 1` | `FAIL 36` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `9`
- Resolved failures: `3`
- Persistent failures: `33`
- Site regressions: `9`
- Step regressions: `18`

## New Failures

- **analdin**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **fapello**: `PASS -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos
- **freshporno**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **hentaicity**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **redtube**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **sxyprn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **tube8**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **xhamster**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh Oh: No video found.)
- **xoxostream**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (XOXOstream: No video found!)

## Resolved Failures

- **anybunny**: `FAIL -> PASS`
- **mangoporn**: `FAIL -> PASS`
- **youporn**: `FAIL -> PASS`

## Persistent Failures

- **85po**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (notify: )
- **avple**: `FAIL -> FAIL` (BLOCKED) | search: Search for 'latina' returned no videos (FlareSolverr: Cloudflare detected, solving challenge...)
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **eroticmv**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (notify: )
- **hanime**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **hentai-moon**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **hentai2w**: `FAIL -> FAIL` (PARSER) | list: List returned no videos
- **hentaidude**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Notify: No videos found)
- **hentaihavenco**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **hentaistream**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **hpjav**: `FAIL -> FAIL` (ENV) | search: Search for 'latina' returned no videos (FlareSolverr Failed: FlareSolverr error for https://hpjav.in/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1)
- **hypnotube**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **ikisoda**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **javgg**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **kissjav**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications)
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page)
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **pornmd**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **sextb**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications)
- **terebon**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **txxx**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications)
- **uflash**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **watcherotic**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (notify: )
- **xlovecam**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1

## Step Regressions

- **analdin** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **analdin** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **fapello** `search`: `PASS -> FAIL` (PARSER) | Search for 'kylie' returned no videos
- **fapello** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **freshporno** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **freshporno** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **hentaicity** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **hentaicity** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **redtube** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **redtube** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **sxyprn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **sxyprn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **tube8** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **tube8** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xhamster** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh Oh: No video found.)
- **xhamster** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xoxostream** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (XOXOstream: No video found!)
- **xoxostream** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

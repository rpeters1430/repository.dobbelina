# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 173` | `WARN 2` | `FAIL 32` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 180` | `WARN 2` | `FAIL 25` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `10`
- Resolved failures: `3`
- Persistent failures: `22`
- Site regressions: `10`
- Step regressions: `21`

## New Failures

- **eporner**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **freshporno**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **hentaicity**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **javgg**: `PASS -> FAIL` (PARSER) | search: Search for 'milf' returned no videos (Oh oh: It looks like this website is down.)
- **justfullporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **someporn**: `PASS -> FAIL` (PARSER) | list: List returned no videos
- **sxyprn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **txxx**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **xhamster**: `PASS -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh Oh: No playable video found.
- **yespornvip**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: Nothing found!)

## Resolved Failures

- **mangoporn**: `FAIL -> PASS`
- **pornmd**: `FAIL -> PASS`
- **sexyporn**: `FAIL -> PASS`

## Persistent Failures

- **avple**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Error: Unable to find video source ⚠️ [FLAKY: 60.0%]
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 50.0%]
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 50.0%]
- **hentai2w**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **hentaidude**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 60.0%]
- **hpjav**: `FAIL -> FAIL` (ENV) | search: Search for 'latina' returned no videos (FlareSolverr Failed: FlareSolverr error for https://hpjav.in/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1) ⚠️ [FLAKY: 60.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 60.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **kissjav**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 60.0%]
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 60.0%]
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 60.0%]
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 60.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 60.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 60.0%]
- **uflash**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **xnxx**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: Couldn't find a playable link
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **youporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos

## Step Regressions

- **eporner** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **eporner** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **freshporno** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **freshporno** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **hentaicity** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **hentaicity** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **javgg** `search`: `PASS -> FAIL` (PARSER) | Search for 'milf' returned no videos (Oh oh: It looks like this website is down.)
- **javgg** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **justfullporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **justfullporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **someporn** `list`: `PASS -> FAIL` (PARSER) | List returned no videos
- **someporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **someporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **sxyprn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **sxyprn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **txxx** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **txxx** `search_play`: `SKIP -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xhamster** `play`: `PASS -> FAIL` (PLAYBACK) | Site could not find a stream: Oh Oh: No playable video found.
- **xhamster** `search_play`: `PASS -> FAIL` (PLAYBACK) | Site could not find a stream: Oh Oh: No playable video found.
- **yespornvip** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: Nothing found!)
- **yespornvip** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

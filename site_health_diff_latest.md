# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 164` | `WARN 4` | `FAIL 39` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 174` | `WARN 3` | `FAIL 30` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `12`
- Resolved failures: `3`
- Persistent failures: `27`
- Site regressions: `12`
- Step regressions: `26`

## New Failures

- **archivebate**: `PASS -> FAIL` (NETWORK) | main: ReadTimeout: HTTPSConnectionPool(host='archivebate.com', port=443): Read timed out. (read timeout=15)
- **ecamrips**: `PASS -> FAIL` (PARSER) | search: Search for 'meybaldini' returned no videos (Oh oh: It looks like this website is down.)
- **eporner**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **hentaicity**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **livecamrips**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **nonktube**: `PASS -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications)
- **redtube**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **sexyporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **sxyprn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 60.0%]
- **xhamster**: `PASS -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh Oh: No playable video found. ⚠️ [FLAKY: 60.0%]
- **xlovecam**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **xoxostream**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (XOXOstream: No video found!)

## Resolved Failures

- **perverzija**: `FAIL -> PASS`
- **rule34video**: `FAIL -> PASS`
- **xnxx**: `FAIL -> WARN`

## Persistent Failures

- **aagmaalpro**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://aagmal.my/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 0.0%]
- **freshporno**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 20.0%]
- **hentaidude**: `FAIL -> FAIL` (PARSER) | search: Search for 'milf' returned no videos (Notify: No videos found) ⚠️ [FLAKY: 40.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 0.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 0.0%]
- **justfullporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **noodlemagazine**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **onlyjerk**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://onlyjerk.net/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 0.0%]
- **pimpbunny**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **pornez**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 10.0%]
- **pornmd**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 10.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **pornslash**: `FAIL -> FAIL` (CODE) | play: ValueError: No video stream found! ⚠️ [FLAKY: 0.0%]
- **pornxp**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 20.0%]
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **terebon**: `FAIL -> FAIL` (PARSER) | search: Search for 'анал' returned no videos ⚠️ [FLAKY: 30.0%]
- **uflash**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: Couldn't find video source ⚠️ [FLAKY: 0.0%]
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]

## Step Regressions

- **archivebate** `list`: `PASS -> FAIL` (NETWORK) | ReadTimeout: HTTPSConnectionPool(host='archivebate.com', port=443): Read timed out. (read timeout=15)
- **archivebate** `main`: `PASS -> FAIL` (NETWORK) | ReadTimeout: HTTPSConnectionPool(host='archivebate.com', port=443): Read timed out. (read timeout=15)
- **ecamrips** `search`: `PASS -> FAIL` (PARSER) | Search for 'meybaldini' returned no videos (Oh oh: It looks like this website is down.)
- **ecamrips** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **eporner** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **eporner** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **hentaicity** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **hentaicity** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **livecamrips** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **livecamrips** `search_play`: `SKIP -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **nonktube** `play`: `SKIP -> FAIL` (PLAYBACK) | Play function executed but no playback URL captured (no notifications)
- **nonktube** `search_play`: `SKIP -> FAIL` (PLAYBACK) | Play function executed but no playback URL captured (no notifications)
- **pimpbunny** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **redtube** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **redtube** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **sexyporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **sexyporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **sxyprn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **sxyprn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **uflash** `play`: `SKIP -> FAIL` (PLAYBACK) | Site could not find a stream: Oh oh: Couldn't find video source
- **xhamster** `play`: `PASS -> FAIL` (PLAYBACK) | Site could not find a stream: Oh Oh: No playable video found.
- **xhamster** `search_play`: `PASS -> FAIL` (PLAYBACK) | Site could not find a stream: Oh Oh: No playable video found.
- **xlovecam** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **xlovecam** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xoxostream** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (XOXOstream: No video found!)
- **xoxostream** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

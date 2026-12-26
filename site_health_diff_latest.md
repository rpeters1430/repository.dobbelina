# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 163` | `WARN 3` | `FAIL 41` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 169` | `WARN 3` | `FAIL 35` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `7`
- Resolved failures: `1`
- Persistent failures: `34`
- Site regressions: `7`
- Step regressions: `15`

## New Failures

- **beemtube**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **peekvids**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **perverzija**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **redtube**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **sexyporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **speedporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **xnxx**: `PASS -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: Couldn't find a playable link

## Resolved Failures

- **youporn**: `FAIL -> PASS`

## Persistent Failures

- **aagmaalpro**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://aagmal.my/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **analdin**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 60.0%]
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **eporner**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 20.0%]
- **freshporno**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 30.0%]
- **hentaicity**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 40.0%]
- **hentaidude**: `FAIL -> FAIL` (PARSER) | search: Search for 'milf' returned no videos (Notify: No videos found) ⚠️ [FLAKY: 60.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 0.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **kissjav**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 10.0%]
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **noodlemagazine**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 0.0%]
- **pimpbunny**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **pornez**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 50.0%]
- **pornmd**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **pornslash**: `FAIL -> FAIL` (CODE) | play: ValueError: No video stream found! ⚠️ [FLAKY: 30.0%]
- **pornxp**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 40.0%]
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **sxyprn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 40.0%]
- **terebon**: `FAIL -> FAIL` (PARSER) | search: Search for 'анал' returned no videos
- **trannyteca**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 10.0%]
- **uflash**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xhamster**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh Oh: No video found.) ⚠️ [FLAKY: 40.0%]
- **xlovecam**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **xozilla**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]

## Step Regressions

- **beemtube** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **beemtube** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **peekvids** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **peekvids** `search_play`: `SKIP -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **perverzija** `search`: `SKIP -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **perverzija** `search_play`: `SKIP -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **pimpbunny** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **redtube** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **redtube** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **sexyporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **sexyporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **speedporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **speedporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xnxx** `play`: `SKIP -> FAIL` (PLAYBACK) | Site could not find a stream: Oh oh: Couldn't find a playable link
- **xnxx** `search_play`: `PASS -> FAIL` (PLAYBACK) | Site could not find a stream: Oh oh: Couldn't find a playable link

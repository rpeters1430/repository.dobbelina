# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 175` | `WARN 2` | `FAIL 30` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 176` | `WARN 2` | `FAIL 29` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `4`
- Resolved failures: `3`
- Persistent failures: `26`
- Site regressions: `4`
- Step regressions: `8`

## New Failures

- **freshporno**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 50.0%]
- **justfullporn**: `PASS -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://justfullporn.net/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **pornez**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **xoxostream**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (XOXOstream: No video found!)

## Resolved Failures

- **mangoporn**: `FAIL -> PASS`
- **xnxx**: `FAIL -> PASS`
- **xozilla**: `FAIL -> PASS`

## Persistent Failures

- **aagmaalpro**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://aagmal.my/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **eporner**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 20.0%]
- **hpjav**: `FAIL -> FAIL` (ENV) | search: Search for 'sub' returned no videos (FlareSolverr Failed: FlareSolverr error for https://hpjav.in/?s=sub: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1) ⚠️ [FLAKY: 0.0%]
- **hqporner**: `FAIL -> FAIL` (NETWORK) | Site process timed out after 140s ⚠️ [FLAKY: 20.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 0.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **kissjav**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 40.0%]
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **noodlemagazine**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 0.0%]
- **pimpbunny**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: PimpBunny: Could not find video link ⚠️ [FLAKY: 10.0%]
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **pornmd**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **pornslash**: `FAIL -> FAIL` (CODE) | play: ValueError: No video stream found!
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **trannyteca**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://www.trannyteca.com/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **uflash**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xlovecam**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]

## Step Regressions

- **freshporno** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **freshporno** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **justfullporn** `main`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://justfullporn.net/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **pornez** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **pornez** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **porno365** `play`: `SKIP -> FAIL` (PLAYBACK) | Play function executed but no playback URL captured (no notifications)
- **xoxostream** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (XOXOstream: No video found!)
- **xoxostream** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

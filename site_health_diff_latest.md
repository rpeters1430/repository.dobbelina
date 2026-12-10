# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 172` | `WARN 2` | `FAIL 33` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 167` | `WARN 3` | `FAIL 37` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `3`
- Resolved failures: `7`
- Persistent failures: `30`
- Site regressions: `3`
- Step regressions: `6`

## New Failures

- **eporner**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **fullxcinema**: `WARN -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications)
- **xozilla**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)

## Resolved Failures

- **pornmd**: `FAIL -> PASS`
- **pornone**: `FAIL -> PASS`
- **sexyporn**: `FAIL -> PASS`
- **trendyporn**: `FAIL -> PASS`
- **tube8**: `FAIL -> PASS`
- **txxx**: `FAIL -> PASS`
- **xnxx**: `FAIL -> PASS`

## Persistent Failures

- **aagmaalpro**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://aagmal.my/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **anybunny**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 0.0%]
- **freshporno**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 30.0%]
- **hentai2w**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **hentaidude**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **hpjav**: `FAIL -> FAIL` (ENV) | search: Search for 'latina' returned no videos (FlareSolverr Failed: FlareSolverr error for https://hpjav.in/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1) ⚠️ [FLAKY: 0.0%]
- **hqporner**: `FAIL -> FAIL` (NETWORK) | Site process timed out after 140s
- **hypnotube**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 0.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **justfullporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 20.0%]
- **kissjav**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 20.0%]
- **mangoporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 50.0%]
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **noodlemagazine**: `FAIL -> FAIL` (PARSER) | list: List returned no videos
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 0.0%]
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **speedporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (SpeedPorn: No results found)
- **uflash**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: Couldn't find video source ⚠️ [FLAKY: 0.0%]
- **vaginanl**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **watchpornx**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **youporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 50.0%]

## Step Regressions

- **eporner** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **eporner** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **fullxcinema** `search_play`: `PASS -> FAIL` (PLAYBACK) | Play function executed but no playback URL captured (no notifications)
- **uflash** `play`: `SKIP -> FAIL` (PLAYBACK) | Site could not find a stream: Oh oh: Couldn't find video source
- **xozilla** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **xozilla** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

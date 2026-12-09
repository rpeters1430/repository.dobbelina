# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 167` | `WARN 3` | `FAIL 37` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 175` | `WARN 2` | `FAIL 30` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `12`
- Resolved failures: `5`
- Persistent failures: `25`
- Site regressions: `13`
- Step regressions: `23`

## New Failures

- **anybunny**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **hqporner**: `PASS -> FAIL` (NETWORK) | Site process timed out after 140s
- **noodlemagazine**: `PASS -> FAIL` (PARSER) | list: List returned no videos
- **pornmd**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **pornone**: `PASS -> FAIL` (PLAYBACK) | search_play: Play function executed but no playback URL captured (no notifications)
- **sexyporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **speedporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (SpeedPorn: No results found)
- **trendyporn**: `PASS -> FAIL` (NETWORK) | search: TimeoutError: The read operation timed out
- **tube8**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **watchpornx**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **xnxx**: `PASS -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: Couldn't find a playable link
- **youporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 50.0%]

## Resolved Failures

- **analdin**: `FAIL -> PASS`
- **hentaicity**: `FAIL -> PASS`
- **sxyprn**: `FAIL -> PASS`
- **xhamster**: `FAIL -> PASS`
- **xlovecam**: `FAIL -> PASS`

## Persistent Failures

- **aagmaalpro**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://aagmal.my/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 10.0%]
- **freshporno**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 40.0%]
- **hentai2w**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **hentaidude**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **hpjav**: `FAIL -> FAIL` (ENV) | search: Search for 'latina' returned no videos (FlareSolverr Failed: FlareSolverr error for https://hpjav.in/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1) ⚠️ [FLAKY: 0.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 0.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **justfullporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **kissjav**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 20.0%]
- **mangoporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 50.0%]
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 0.0%]
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **txxx**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 30.0%]
- **uflash**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **vaginanl**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]

## Step Regressions

- **anybunny** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **anybunny** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **fullxcinema** `play`: `PASS -> FAIL` (PLAYBACK) | Play function executed but no playback URL captured (no notifications)
- **noodlemagazine** `list`: `SKIP -> FAIL` (PARSER) | List returned no videos
- **pornmd** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **pornmd** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **pornone** `search_play`: `PASS -> FAIL` (PLAYBACK) | Play function executed but no playback URL captured (no notifications)
- **sexyporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **sexyporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **speedporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (SpeedPorn: No results found)
- **speedporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **trendyporn** `search`: `PASS -> FAIL` (NETWORK) | TimeoutError: The read operation timed out
- **trendyporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **tube8** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **tube8** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **txxx** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **uflash** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **watchpornx** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **watchpornx** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xnxx** `play`: `PASS -> FAIL` (PLAYBACK) | Site could not find a stream: Oh oh: Couldn't find a playable link
- **xnxx** `search_play`: `PASS -> FAIL` (PLAYBACK) | Site could not find a stream: Oh oh: Couldn't find a playable link
- **youporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **youporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

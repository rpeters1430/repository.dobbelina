# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 167` | `WARN 3` | `FAIL 36` | `ERROR 0` | `SKIP 3`
- Previous: `PASS 170` | `WARN 4` | `FAIL 32` | `ERROR 0` | `SKIP 3`

## Delta Summary

- New failures: `10`
- Resolved failures: `6`
- Persistent failures: `26`
- Site regressions: `11`
- Step regressions: `18`

## New Failures

- **ecamrips**: `PASS -> FAIL` (PARSER) | search: Search for 'meybaldini' returned no videos (Oh oh: It looks like this website is down.)
- **hqporner**: `PASS -> FAIL` (NETWORK) | Site process timed out after 140s ⚠️ [FLAKY: 60.0%]
- **justfullporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **mangoporn**: `PASS -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://mangoporn.net/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **onlyjerk**: `PASS -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://onlyjerk.net/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **sexyporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **watchpornx**: `PASS -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://watchpornx.com/adult: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **xlovecam**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **xoxostream**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (XOXOstream: No video found!) ⚠️ [FLAKY: 60.0%]
- **xozilla**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 60.0%]

## Resolved Failures

- **beemtube**: `FAIL -> PASS`
- **freshporno**: `FAIL -> PASS`
- **pornmd**: `FAIL -> PASS`
- **pornroom**: `FAIL -> PASS`
- **trannyteca**: `FAIL -> PASS`
- **youporn**: `FAIL -> PASS`

## Persistent Failures

- **aagmaalpro**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://aagmal.my/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **eporner**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 40.0%]
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 0.0%]
- **hentaidude**: `FAIL -> FAIL` (PARSER) | search: Search for 'milf' returned no videos (Notify: No videos found) ⚠️ [FLAKY: 60.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 0.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 0.0%]
- **kissjav**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 10.0%]
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **noodlemagazine**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 0.0%]
- **perverzija**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **pimpbunny**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porndoe.com/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **pornez**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **pornslash**: `FAIL -> FAIL` (CODE) | play: ValueError: No video stream found! ⚠️ [FLAKY: 20.0%]
- **pornxp**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 30.0%]
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **terebon**: `FAIL -> FAIL` (PARSER) | search: Search for 'анал' returned no videos ⚠️ [FLAKY: 50.0%]
- **uflash**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: Couldn't find video source ⚠️ [FLAKY: 0.0%]
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]

## Step Regressions

- **ecamrips** `search`: `PASS -> FAIL` (PARSER) | Search for 'meybaldini' returned no videos (Oh oh: It looks like this website is down.)
- **ecamrips** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **justfullporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **justfullporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **mangoporn** `main`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://mangoporn.net/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **onlyjerk** `search`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://onlyjerk.net/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **pimpbunny** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **porndoe** `main`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://porndoe.com/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **sexyporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **sexyporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **uflash** `play`: `SKIP -> FAIL` (PLAYBACK) | Site could not find a stream: Oh oh: Couldn't find video source
- **watchpornx** `main`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://watchpornx.com/adult: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **xlovecam** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **xlovecam** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xoxostream** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (XOXOstream: No video found!)
- **xoxostream** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xozilla** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **xozilla** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

## Improvements

- **missav**: `SKIP -> PASS`
- **sextb**: `WARN -> PASS`

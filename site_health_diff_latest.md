# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 160` | `WARN 2` | `FAIL 44` | `ERROR 0` | `SKIP 3`
- Previous: `PASS 164` | `WARN 4` | `FAIL 39` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `7`
- Resolved failures: `2`
- Persistent failures: `37`
- Site regressions: `8`
- Step regressions: `12`

## New Failures

- **analdin**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **erothots**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **film1k**: `WARN -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 10.0%]
- **heavyfetish**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **peekvids**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **pornroom**: `PASS -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://thepornroom.com/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **watchpornx**: `PASS -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://watchpornx.com/adult: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1

## Resolved Failures

- **eporner**: `FAIL -> PASS`
- **nonktube**: `FAIL -> PASS`

## Persistent Failures

- **aagmaalpro**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://aagmal.my/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **archivebate**: `FAIL -> FAIL` (PARSER) | list: List returned no videos
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **ecamrips**: `FAIL -> FAIL` (PARSER) | search: Search for 'meybaldini' returned no videos (Oh oh: It looks like this website is down.)
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 0.0%]
- **freshporno**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 10.0%]
- **hentaicity**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 50.0%]
- **hentaidude**: `FAIL -> FAIL` (PARSER) | search: Search for 'milf' returned no videos (Notify: No videos found) ⚠️ [FLAKY: 30.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 0.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 0.0%]
- **justfullporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **livecamrips**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **noodlemagazine**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **onlyjerk**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://onlyjerk.net/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 0.0%]
- **pimpbunny**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **pornez**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **pornmd**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 10.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **pornslash**: `FAIL -> FAIL` (CODE) | play: ValueError: No video stream found! ⚠️ [FLAKY: 0.0%]
- **pornxp**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 10.0%]
- **redtube**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **sexyporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **sxyprn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 50.0%]
- **terebon**: `FAIL -> FAIL` (PARSER) | search: Search for 'анал' returned no videos ⚠️ [FLAKY: 20.0%]
- **uflash**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: Couldn't find video source ⚠️ [FLAKY: 0.0%]
- **xhamster**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh Oh: No video found.) ⚠️ [FLAKY: 50.0%]
- **xlovecam**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **xoxostream**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (XOXOstream: No video found!) ⚠️ [FLAKY: 60.0%]
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 0.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]

## Step Regressions

- **analdin** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **analdin** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **erothots** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **erothots** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **film1k** `search_play`: `PASS -> FAIL` (PLAYBACK) | Play function executed but no playback URL captured (no notifications)
- **heavyfetish** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **heavyfetish** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **peekvids** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **peekvids** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **pornroom** `search`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://thepornroom.com/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **watchpornx** `main`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://watchpornx.com/adult: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **xhamster** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh Oh: No video found.)

## Improvements

- **xnxx**: `WARN -> PASS`

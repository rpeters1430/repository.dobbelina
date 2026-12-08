# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 175` | `WARN 2` | `FAIL 30` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 174` | `WARN 3` | `FAIL 29` | `ERROR 0` | `SKIP 3`

## Delta Summary

- New failures: `8`
- Resolved failures: `7`
- Persistent failures: `22`
- Site regressions: `8`
- Step regressions: `17`

## New Failures

- **aagmaalpro**: `PASS -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://aagmal.my/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **analdin**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 60.0%]
- **freshporno**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 40.0%]
- **hentaicity**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 50.0%]
- **sxyprn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 30.0%]
- **txxx**: `PASS -> FAIL` (NETWORK) | search_play: URLError: <urlopen error timed out> ⚠️ [FLAKY: 30.0%]
- **vaginanl**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **xhamster**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh Oh: No video found.) ⚠️ [FLAKY: 30.0%]

## Resolved Failures

- **eporner**: `FAIL -> PASS`
- **hqporner**: `FAIL -> PASS`
- **pornmd**: `FAIL -> PASS`
- **pornroom**: `FAIL -> PASS`
- **sexyporn**: `FAIL -> PASS`
- **xozilla**: `FAIL -> PASS`
- **youporn**: `FAIL -> PASS`

## Persistent Failures

- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 20.0%]
- **hentai2w**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **hentaidude**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **hpjav**: `FAIL -> FAIL` (ENV) | search: Search for 'latina' returned no videos (FlareSolverr Failed: FlareSolverr error for https://hpjav.in/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1) ⚠️ [FLAKY: 0.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 0.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **justfullporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **kissjav**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 20.0%]
- **mangoporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 60.0%]
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 0.0%]
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **uflash**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: Couldn't find video source ⚠️ [FLAKY: 0.0%]
- **xlovecam**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]

## Step Regressions

- **aagmaalpro** `main`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://aagmal.my/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **analdin** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **analdin** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **freshporno** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **freshporno** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **hentaicity** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **hentaicity** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **mangoporn** `search`: `SKIP -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **mangoporn** `search_play`: `SKIP -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **sxyprn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **sxyprn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **txxx** `search_play`: `PASS -> FAIL` (NETWORK) | URLError: <urlopen error timed out>
- **uflash** `play`: `SKIP -> FAIL` (PLAYBACK) | Site could not find a stream: Oh oh: Couldn't find video source
- **vaginanl** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **vaginanl** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xhamster** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh Oh: No video found.)
- **xhamster** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

## Improvements

- **missav**: `SKIP -> PASS`
- **sextb**: `WARN -> PASS`

# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 165` | `WARN 2` | `FAIL 40` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 164` | `WARN 2` | `FAIL 40` | `ERROR 0` | `SKIP 3`

## Delta Summary

- New failures: `4`
- Resolved failures: `4`
- Persistent failures: `36`
- Site regressions: `4`
- Step regressions: `14`

## New Failures

- **analdin**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 50.0%]
- **hentaicity**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 40.0%]
- **speedporn**: `SKIP -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (SpeedPorn: No results found) ⚠️ [FLAKY: 40.0%]
- **viralvideosporno**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos

## Resolved Failures

- **camhub**: `FAIL -> PASS`
- **ecamrips**: `FAIL -> PASS`
- **hqporner**: `FAIL -> PASS`
- **peekvids**: `FAIL -> PASS`

## Persistent Failures

- **aagmaalpro**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://aagmal.my/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 30.0%]
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **eporner**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 50.0%]
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 0.0%]
- **freshporno**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 40.0%]
- **fullxcinema**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 40.0%]
- **hentai2w**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **hentaidude**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **hpjav**: `FAIL -> FAIL` (ENV) | search: Search for 'latina' returned no videos (FlareSolverr Failed: FlareSolverr error for https://hpjav.in/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1) ⚠️ [FLAKY: 0.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 0.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **kissjav**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 40.0%]
- **mangoporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 10.0%]
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **noodlemagazine**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 40.0%]
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 0.0%]
- **pimpbunny**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **pornmd**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 20.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **redtube**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **sexyporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **sxyprn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 30.0%]
- **trannyteca**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://www.trannyteca.com/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **uflash**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **vaginanl**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **watchpornx**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **xhamster**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh Oh: No video found.) ⚠️ [FLAKY: 30.0%]
- **xlovecam**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 40.0%]
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **youporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]

## Step Regressions

- **analdin** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **analdin** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **eporner** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **hentaicity** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **hentaicity** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **speedporn** `search`: `SKIP -> FAIL` (PARSER) | Search for 'latina' returned no videos (SpeedPorn: No results found)
- **speedporn** `search_play`: `SKIP -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **trannyteca** `main`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://www.trannyteca.com/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **uflash** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **viralvideosporno** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **viralvideosporno** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **watchpornx** `search`: `SKIP -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **watchpornx** `search_play`: `SKIP -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xhamster** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh Oh: No video found.)

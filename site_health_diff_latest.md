# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 164` | `WARN 2` | `FAIL 40` | `ERROR 0` | `SKIP 3`
- Previous: `PASS 165` | `WARN 2` | `FAIL 40` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `6`
- Resolved failures: `6`
- Persistent failures: `34`
- Site regressions: `6`
- Step regressions: `18`

## New Failures

- **ecamrips**: `PASS -> FAIL` (PARSER) | search: Search for 'meybaldini' returned no videos (Oh oh: It looks like this website is down.)
- **eporner**: `PASS -> FAIL` (CODE) | play: IndexError: list index out of range ⚠️ [FLAKY: 50.0%]
- **kissjav**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 50.0%]
- **peekvids**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **redtube**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **sexyporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]

## Resolved Failures

- **analdin**: `FAIL -> PASS`
- **anybunny**: `FAIL -> PASS`
- **avple**: `FAIL -> PASS`
- **hentaicity**: `FAIL -> PASS`
- **pornez**: `FAIL -> PASS`
- **speedporn**: `FAIL -> SKIP`

## Persistent Failures

- **aagmaalpro**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://aagmal.my/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 40.0%]
- **camhub**: `FAIL -> FAIL` (PARSER) | list: List returned no videos
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 0.0%]
- **freshporno**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 40.0%]
- **fullxcinema**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 50.0%]
- **hentai2w**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **hentaidude**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **hpjav**: `FAIL -> FAIL` (ENV) | search: Search for 'latina' returned no videos (FlareSolverr Failed: FlareSolverr error for https://hpjav.in/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1) ⚠️ [FLAKY: 0.0%]
- **hqporner**: `FAIL -> FAIL` (NETWORK) | Site process timed out after 140s ⚠️ [FLAKY: 40.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 0.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **mangoporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 20.0%]
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **noodlemagazine**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 50.0%]
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 0.0%]
- **pimpbunny**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **pornmd**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 20.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **sxyprn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 30.0%]
- **trannyteca**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **uflash**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: Couldn't find video source ⚠️ [FLAKY: 0.0%]
- **vaginanl**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 40.0%]
- **watchpornx**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://watchpornx.com/adult: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 40.0%]
- **xhamster**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh Oh: No playable video found. ⚠️ [FLAKY: 30.0%]
- **xlovecam**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 50.0%]
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **youporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 40.0%]

## Step Regressions

- **camhub** `list`: `SKIP -> FAIL` (PARSER) | List returned no videos
- **ecamrips** `search`: `PASS -> FAIL` (PARSER) | Search for 'meybaldini' returned no videos (Oh oh: It looks like this website is down.)
- **ecamrips** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **eporner** `play`: `PASS -> FAIL` (CODE) | IndexError: list index out of range
- **eporner** `search_play`: `PASS -> FAIL` (CODE) | IndexError: list index out of range
- **kissjav** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **kissjav** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **peekvids** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **peekvids** `search_play`: `SKIP -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **redtube** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **redtube** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **sexyporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **sexyporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **trannyteca** `search`: `SKIP -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **trannyteca** `search_play`: `SKIP -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **uflash** `play`: `SKIP -> FAIL` (PLAYBACK) | Site could not find a stream: Oh oh: Couldn't find video source
- **watchpornx** `main`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://watchpornx.com/adult: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **xhamster** `play`: `SKIP -> FAIL` (PLAYBACK) | Site could not find a stream: Oh Oh: No playable video found.

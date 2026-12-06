# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 169` | `WARN 3` | `FAIL 35` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 177` | `WARN 3` | `FAIL 27` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `11`
- Resolved failures: `3`
- Persistent failures: `24`
- Site regressions: `12`
- Step regressions: `21`

## New Failures

- **anybunny**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **eporner**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **hqporner**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **kissjav**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 40.0%]
- **mangoporn**: `PASS -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://mangoporn.net/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **peekvids**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **pornroom**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **txxx**: `WARN -> FAIL` (NETWORK) | search_play: URLError: <urlopen error timed out> ⚠️ [FLAKY: 40.0%]
- **watchpornx**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **xlovecam**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **xozilla**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)

## Resolved Failures

- **freshporno**: `FAIL -> PASS`
- **javseen**: `FAIL -> PASS`
- **youporn**: `FAIL -> PASS`

## Persistent Failures

- **analdin**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 25.0%]
- **hentai2w**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **hentaicity**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 50.0%]
- **hentaidude**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 20.0%]
- **hpjav**: `FAIL -> FAIL` (ENV) | search: Search for 'latina' returned no videos (FlareSolverr Failed: FlareSolverr error for https://hpjav.in/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1) ⚠️ [FLAKY: 20.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 20.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 20.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 20.0%]
- **justfullporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 50.0%]
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 20.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 20.0%]
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 20.0%]
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 20.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 20.0%]
- **pornmd**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 40.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 20.0%]
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 20.0%]
- **sxyprn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 40.0%]
- **uflash**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 20.0%]
- **xhamster**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh Oh: No video found.) ⚠️ [FLAKY: 40.0%]
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 20.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]

## Step Regressions

- **anybunny** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **anybunny** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **eporner** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **eporner** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **hqporner** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **hqporner** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **kissjav** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **kissjav** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **mangoporn** `main`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://mangoporn.net/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **peekvids** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **peekvids** `search_play`: `SKIP -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **pornroom** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **pornroom** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **sextb** `categories`: `SKIP -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://sextb.net/genres: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **txxx** `search_play`: `PASS -> FAIL` (NETWORK) | URLError: <urlopen error timed out>
- **watchpornx** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **watchpornx** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xlovecam** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **xlovecam** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xozilla** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.)
- **xozilla** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

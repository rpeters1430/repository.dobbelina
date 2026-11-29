# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 170` | `WARN 1` | `FAIL 36` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 157` | `WARN 1` | `FAIL 49` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `2`
- Resolved failures: `15`
- Persistent failures: `34`
- Site regressions: `2`
- Step regressions: `3`

## New Failures

- **mangoporn**: `PASS -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://mangoporn.net/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **xlovecam**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos

## Resolved Failures

- **eporner**: `FAIL -> PASS`
- **freshporno**: `FAIL -> PASS`
- **justfullporn**: `FAIL -> PASS`
- **naughtyblog**: `FAIL -> PASS`
- **nonktube**: `FAIL -> PASS`
- **peekvids**: `FAIL -> PASS`
- **perverzija**: `FAIL -> PASS`
- **pornkai**: `FAIL -> PASS`
- **sexyporn**: `FAIL -> PASS`
- **sxyprn**: `FAIL -> PASS`
- **tube8**: `FAIL -> PASS`
- **watchpornx**: `FAIL -> PASS`
- **xhamster**: `FAIL -> PASS`
- **xozilla**: `FAIL -> PASS`
- **xxthots**: `FAIL -> PASS`

## Persistent Failures

- **85po**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (notify: )
- **anybunny**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **avple**: `FAIL -> FAIL` (BLOCKED) | search: Search for 'latina' returned no videos (FlareSolverr: Cloudflare detected, solving challenge...)
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **eroticmv**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (notify: )
- **hanime**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **hentai-moon**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **hentai2w**: `FAIL -> FAIL` (PARSER) | list: List returned no videos
- **hentaidude**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Notify: No videos found)
- **hentaihavenco**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **hentaistream**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **hpjav**: `FAIL -> FAIL` (ENV) | search: Search for 'latina' returned no videos (FlareSolverr Failed: FlareSolverr error for https://hpjav.in/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1)
- **hypnotube**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **ikisoda**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **javgg**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **kissjav**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications)
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page)
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **pornmd**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **sextb**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications)
- **terebon**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **txxx**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications)
- **uflash**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **watcherotic**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (notify: )
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **youporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos

## Step Regressions

- **mangoporn** `main`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://mangoporn.net/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **xlovecam** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **xlovecam** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

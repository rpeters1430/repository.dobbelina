# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 180` | `WARN 2` | `FAIL 25` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 164` | `WARN 1` | `FAIL 42` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `4`
- Resolved failures: `21`
- Persistent failures: `21`
- Site regressions: `4`
- Step regressions: `8`

## New Failures

- **mangoporn**: `PASS -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://mangoporn.net/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **sexyporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **xnxx**: `PASS -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: Couldn't find a playable link
- **youporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos

## Resolved Failures

- **85po**: `FAIL -> PASS`
- **analdin**: `FAIL -> PASS`
- **eroticmv**: `FAIL -> PASS`
- **freshporno**: `FAIL -> PASS`
- **hanime**: `FAIL -> WARN`
- **hentai-moon**: `FAIL -> PASS`
- **hentaicity**: `FAIL -> PASS`
- **hentaihavenco**: `FAIL -> PASS`
- **hentaistream**: `FAIL -> PASS`
- **ikisoda**: `FAIL -> PASS`
- **javgg**: `FAIL -> PASS`
- **redtube**: `FAIL -> PASS`
- **sextb**: `FAIL -> PASS`
- **sxyprn**: `FAIL -> PASS`
- **terebon**: `FAIL -> PASS`
- **tube8**: `FAIL -> PASS`
- **txxx**: `FAIL -> PASS`
- **watcherotic**: `FAIL -> PASS`
- **xhamster**: `FAIL -> PASS`
- **xlovecam**: `FAIL -> PASS`
- **xoxostream**: `FAIL -> PASS`

## Persistent Failures

- **avple**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Error: Unable to find video source
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 60.0%]
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 66.7%]
- **hentai2w**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **hentaidude**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications)
- **hpjav**: `FAIL -> FAIL` (ENV) | search: Search for 'latina' returned no videos (FlareSolverr Failed: FlareSolverr error for https://hpjav.in/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1)
- **hypnotube**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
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
- **uflash**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]

## Step Regressions

- **avple** `play`: `SKIP -> FAIL` (PLAYBACK) | Site could not find a stream: Error: Unable to find video source
- **mangoporn** `main`: `PASS -> FAIL` (ENV) | RuntimeError: FlareSolverr error for https://mangoporn.net/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **sexyporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **sexyporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **xnxx** `play`: `PASS -> FAIL` (PLAYBACK) | Site could not find a stream: Oh oh: Couldn't find a playable link
- **xnxx** `search_play`: `PASS -> FAIL` (PLAYBACK) | Site could not find a stream: Oh oh: Couldn't find a playable link
- **youporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **youporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

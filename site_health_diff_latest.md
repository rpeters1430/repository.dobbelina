# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 164` | `WARN 2` | `FAIL 41` | `ERROR 0` | `SKIP 2`
- Previous: `PASS 160` | `WARN 2` | `FAIL 44` | `ERROR 0` | `SKIP 3`

## Delta Summary

- New failures: `5`
- Resolved failures: `8`
- Persistent failures: `36`
- Site regressions: `5`
- Step regressions: `14`

## New Failures

- **anybunny**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **blendporn**: `PASS -> FAIL` (NETWORK) | categories: TimeoutError: The read operation timed out
- **eroticmv**: `PASS -> FAIL` (PARSER) | search: Search for 'milf' returned no videos
- **nonktube**: `PASS -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications)
- **youporn**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]

## Resolved Failures

- **analdin**: `FAIL -> PASS`
- **ecamrips**: `FAIL -> PASS`
- **heavyfetish**: `FAIL -> PASS`
- **peekvids**: `FAIL -> PASS`
- **redtube**: `FAIL -> PASS`
- **sexyporn**: `FAIL -> PASS`
- **watchpornx**: `FAIL -> PASS`
- **xoxostream**: `FAIL -> PASS`

## Persistent Failures

- **aagmaalpro**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://aagmal.my/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **archivebate**: `FAIL -> FAIL` (NETWORK) | list: List URL unavailable in harness (HTTP 503)
- **cumlouder**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://www.cumlouder.com/search/?q=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **erothots**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 0.0%]
- **film1k**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **freshporno**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 10.0%]
- **hentaicity**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 40.0%]
- **hentaidude**: `FAIL -> FAIL` (PARSER) | search: Search for 'milf' returned no videos (Notify: No videos found) ⚠️ [FLAKY: 20.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 0.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 0.0%]
- **justfullporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 60.0%]
- **livecamrips**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **noodlemagazine**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **onlyjerk**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://onlyjerk.net/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 60.0%]
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 0.0%]
- **pimpbunny**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: PimpBunny: Could not find video link ⚠️ [FLAKY: 0.0%]
- **porn4k**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://porn4k.to/page/1/: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]
- **porndoe**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://porndoe.com/search?keywords=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 0.0%]
- **pornez**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **pornmd**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 10.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **pornroom**: `FAIL -> FAIL` (ENV) | search: RuntimeError: FlareSolverr error for https://thepornroom.com/?s=latina: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1
- **pornslash**: `FAIL -> FAIL` (CODE) | play: ValueError: No video stream found! ⚠️ [FLAKY: 0.0%]
- **pornxp**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 0.0%]
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **sxyprn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 40.0%]
- **terebon**: `FAIL -> FAIL` (PARSER) | search: Search for 'анал' returned no videos ⚠️ [FLAKY: 10.0%]
- **uflash**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xhamster**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh Oh: No playable video found. ⚠️ [FLAKY: 40.0%]
- **xlovecam**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 30.0%]
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 0.0%]
- **xtapesla**: `FAIL -> FAIL` (ENV) | main: RuntimeError: FlareSolverr error for https://xtapes.la/?display=tube&filtre=date: Timed out after 35s. Check if FlareSolverr is running at http://localhost:8191/v1 ⚠️ [FLAKY: 10.0%]

## Step Regressions

- **anybunny** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **anybunny** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **blendporn** `categories`: `PASS -> FAIL` (NETWORK) | TimeoutError: The read operation timed out
- **blendporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **blendporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **eroticmv** `search`: `PASS -> FAIL` (PARSER) | Search for 'milf' returned no videos
- **eroticmv** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **nonktube** `play`: `SKIP -> FAIL` (PLAYBACK) | Play function executed but no playback URL captured (no notifications)
- **nonktube** `search_play`: `SKIP -> FAIL` (PLAYBACK) | Play function executed but no playback URL captured (no notifications)
- **pimpbunny** `play`: `SKIP -> FAIL` (PLAYBACK) | Site could not find a stream: PimpBunny: Could not find video link
- **uflash** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **xhamster** `play`: `SKIP -> FAIL` (PLAYBACK) | Site could not find a stream: Oh Oh: No playable video found.
- **youporn** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos
- **youporn** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

## Improvements

- **speedporn**: `SKIP -> PASS`

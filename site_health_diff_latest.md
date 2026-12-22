# Site Health Delta

- Current report: `site_health_latest.json`
- Previous report: `live_smoke_latest.json`

## Snapshot

- Current: `PASS 183` | `WARN 2` | `FAIL 23` | `ERROR 0` | `SKIP 1`
- Previous: `PASS 175` | `WARN 2` | `FAIL 30` | `ERROR 0` | `SKIP 2`

## Delta Summary

- New failures: `4`
- Resolved failures: `11`
- Persistent failures: `19`
- Site regressions: `5`
- Step regressions: `9`

## New Failures

- **hanime**: `WARN -> FAIL` (BLOCKED) | play: RuntimeError: FlareSolverr solved challenge but got HTTP 404 from website ⚠️ [FLAKY: 0.0%]
- **myporntape**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **pornxp**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **rule34video**: `PASS -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)

## Resolved Failures

- **aagmaalpro**: `FAIL -> PASS`
- **cumlouder**: `FAIL -> PASS`
- **eporner**: `FAIL -> PASS`
- **hpjav**: `FAIL -> PASS`
- **hqporner**: `FAIL -> PASS`
- **justfullporn**: `FAIL -> PASS`
- **porn4k**: `FAIL -> PASS`
- **trannyteca**: `FAIL -> PASS`
- **xlovecam**: `FAIL -> PASS`
- **xoxostream**: `FAIL -> PASS`
- **xtapesla**: `FAIL -> PASS`

## Persistent Failures

- **fapello**: `FAIL -> FAIL` (PARSER) | search: Search for 'kylie' returned no videos ⚠️ [FLAKY: 20.0%]
- **freshporno**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like the page does not exist.) ⚠️ [FLAKY: 40.0%]
- **hypnotube**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **javhdporn**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: Oh oh: No video found ⚠️ [FLAKY: 0.0%]
- **javmoe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **kissjav**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.) ⚠️ [FLAKY: 30.0%]
- **mrsexe**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **netflav**: `FAIL -> FAIL` (PLAYBACK) | play: Play function executed but no playback URL captured (no notifications) ⚠️ [FLAKY: 0.0%]
- **noodlemagazine**: `FAIL -> FAIL` (PARSER) | list: List returned no videos ⚠️ [FLAKY: 0.0%]
- **peachurnet**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (PeachUrNet: No videos found on this page) ⚠️ [FLAKY: 0.0%]
- **pimpbunny**: `FAIL -> FAIL` (PLAYBACK) | play: Site could not find a stream: PimpBunny: Could not find video link ⚠️ [FLAKY: 0.0%]
- **porndoe**: `FAIL -> FAIL` (BLOCKED) | search: Search for 'latina' returned no videos (FlareSolverr: Cloudflare detected, solving challenge...) ⚠️ [FLAKY: 0.0%]
- **pornez**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos
- **pornmd**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **porno365**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **pornslash**: `FAIL -> FAIL` (CODE) | play: ValueError: No video stream found!
- **seaporn**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos (Oh oh: It looks like this website is down.) ⚠️ [FLAKY: 0.0%]
- **uflash**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]
- **xsharings**: `FAIL -> FAIL` (PARSER) | search: Search for 'latina' returned no videos ⚠️ [FLAKY: 0.0%]

## Step Regressions

- **film1k** `play`: `PASS -> FAIL` (PLAYBACK) | Play function executed but no playback URL captured (no notifications)
- **hanime** `search_play`: `SKIP -> FAIL` (BLOCKED) | RuntimeError: FlareSolverr solved challenge but got HTTP 404 from website
- **myporntape** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is down.)
- **myporntape** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **porndoe** `search_play`: `SKIP -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **pornxp** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **pornxp** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play
- **rule34video** `search`: `PASS -> FAIL` (PARSER) | Search for 'latina' returned no videos (Oh oh: It looks like this website is too slow.)
- **rule34video** `search_play`: `PASS -> FAIL` (UNKNOWN) | Search failed, so no search result to play

## Improvements

- **pornhoarder**: `SKIP -> PASS`

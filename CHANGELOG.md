# Changelog

Short summary of what each version added; versions follow SemVer.

Version rules (from 0.199.0 on; before, almost every change raised the MINOR number): PATCH = a fix or a refinement of something that exists;
MINOR = a new capability a user can use, or a change that needs the user to act; MAJOR = something that worked breaks. 1.0.0 comes when the
install guide has been proven on other machines. Documentation only gets no version.

## 0.266.4
- **Scenes you have no longer stay under "Missing from Catalog" when Whisparr is off or not answering.** The quality limit came from Whisparr. Without Whisparr (or when it does not answer) the limit of your own quality profile counts; with no limit set, having the scene is enough.

## 0.266.3
- **The Fingerprint check against ThePornDB repeats a throttled request** instead of failing.

## 0.266.2
- **The re-check of Review scenes works at ThePornDB.** Throttled requests are repeated, and one failed lookup no longer loses the scene's other hits.

## 0.266.1
- **The tag switch of the search works in "Missing from Catalog" and in the Activity lists.** It was shown but did nothing there.

## 0.266.0
- **"Dismiss" in Maintenance > Review: Identify Scene** for what no provider will ever know, for one scene or a selection, with a "Dismissed" filter and "Restore". The scene keeps its tag and its file.
- **Unresolved cases are asked at the providers again** (every 30 days, Settings > Jobs, or with a button): a "Later" or "Dismissed" scene comes back to "Open" with a new match (same fingerprint) or a possible one (similar picture: maybe a re-encode, needs review). Nothing is assigned on its own.

## 0.265.15
- **The "Recently found" button shows a number.** "Recently found (32)": how many undecided scenes of earlier months are waiting for a decision.

## 0.265.14
- **"Recently found" no longer lists scenes that are green in the Calendar.** A scene that is new under one watched entity but on the wishlist or imported under another is left out, and so is what the library or Whisparr already has.

## 0.265.13
- **New view "Recently found" on the Releases page.** Next to List and Calendar: the undecided releases (not on the wishlist yet) of the months before the current one, newest finds first, with Add / Add + search / Dismiss and the usual filters. The current month stays in the Calendar.
- **Releases of a studio named VR are VR.** "Tiffany Tatum VR", "CuRatedVR" and the like were stored as flat when the provider had not tagged the scene yet and showed up under Non-VR.

## 0.265.12
- **ThePornDB feeds work again.** ThePornDB now allows at most 25 entries per page; the movie and scene feeds asked for 100 and got "422 Unprocessable Entity". They ask for 25 now.

## 0.265.11
- **A performer listed with the studio's initials ("Aika Monroe Ls") is found under her plain name.** The search and the match drop a last word that is the initials of the studio's name.

## 0.265.10
- **The progress bar of "Search all stuck scenes / movies" is back after a page load while a run is working.** Polling stopped before the bar was on the page.

## 0.265.9
- **"Use for that scene" no longer turns a copy into a second file.** A downloaded file that is identical to a file the library already has is reported as a duplicate on the Import-failed row, and the action refuses it.

## 0.265.8
- **"Use for that scene" no longer ends in "renaming failed: KeyError: 'path'".** When the scene the file is given to already has a file, the result now says it was not renamed because the scene has several files; the button's message is clearer.

## 0.265.7
- **Needs review also offers a studio's release of the same performer when the title differs.** A release of the scene's own studio that names one of its performers and is dated within 45 days is offered under Needs review (never grabbed automatically), nearest date first.

## 0.265.6
- **Scenes titled only by their performer go to Needs review.** At casting-style studios the scene title is just the performer's name, so the search found the right releases but rated them "title does not match". Now a release that starts with the studio, names the performer and is dated within 45 days is offered under Needs review (never grabbed automatically).

## 0.265.5
- **A parent studio's scene of the same title is no longer taken for the scene.** A release that carries the parent studio's name and not the scene's own studio is no longer accepted on its title alone (the parent's name only explains words when the exact date or a credited performer also points at the scene), and such a result no longer ends the search. The wrong-file message now names the other scene's studio and date, e.g. "'Girlfriend Practice' (Family Therapy XXX, 2020-11-14)". Sidecar + plugin (rebuild, Reload plugins).

## 0.265.4
- **"Search all stuck scenes / movies" shows a progress bar that survives a reload.** Activity > Stuck shows "Searching the stuck scenes... 12/87 (title)" with a bar under the buttons, also after a reload; the position is kept by the sidecar and asked again every 3 seconds. Sidecar + plugin (rebuild, Reload plugins).

## 0.265.3
- **The search no longer stops at an old scene with the same title.** When the title query returned only older scenes of the same name (posted long before this scene), the search took them for a lead and never asked the studio + date or performer queries -- although the studio's own release existed. The decision whether to widen the search now applies the same "released before the scene" rule as the final pick. Sidecar + plugin version (rebuild, Reload plugins).

## 0.265.2
- **"No Whisparr" really leaves Whisparr alone.** With the Whisparr scope "no_whisparr" but URL and API key still filled in, the blocklist sync, the safety sweep and the import check kept calling Whisparr (an unreachable Whisparr logged a ConnectionError in the History every day). They now skip like the movie jobs do. Sidecar only (rebuild).

## 0.265.1
- **The search turns down fewer right releases and asks more widely.** The release check knows the scene's studio names (studio, parents, site, and the names the studio was really posted under, learned from your own imports): a release that starts with the studio, a platform prefix or an episode code is no longer refused for those words, and nothing else may be left in the name. A release with the studio, the exact date and only the performer's first name is accepted. The performer queries leave out the studio's regular performer and male performers and, last, ask each woman alone -- a release posted under a studio name we do not know is found that way, and a release of another studio found like this must name nothing else. Sidecar only (rebuild).

## 0.265.0
- **A too-large 2160p release is still a source for the re-encode:** in the last-resort pass a 2160p release above the 2160p limit is taken (up to the new `max_file_gb_2160_source`, default 25 GB), behind every other result, and re-encoded to 1080p at the import. Sidecar + plugin (rebuild, Reload plugins).

## 0.264.2
- **Stuck: a result refused for its size shows its size and limit, and can be accepted anyway** (smallest one, after a confirmation). Sidecar + plugin (rebuild, Reload plugins).

## 0.264.1
- **Stuck: the reasons are buttons above the list** (with their counts), instead of only a drop-down inside the filter panel. Plugin only (Reload plugins).

## 0.264.0
- **Activity > Stuck says why a scene is stuck:** a reason in words on each row, and filters by Reason (nothing found / only other scenes / not in the quality profile / blocklisted / download failed / search problem) and by Age. Torrent results and failed torrent downloads are covered. Sidecar + plugin (rebuild, Reload plugins).

## 0.263.2
- **The download folder is cleaned after an import.** When the download client reports a finished job as its single file, the empty job folder stayed behind; it is now removed (only empty folders, never a file). Sidecar only (rebuild).

## 0.263.1
- **Pairing filter on the Releases tab** of a performer or studio page (B/G, G/G, B/G/G, ...), with the number of scenes per pairing; "Dismiss all matching" obeys it. Sidecar + plugin (rebuild, Reload plugins).

## 0.263.0
- **Convert: failed files can be worked through.** The page opens on "Failed" when nothing else waits, failures are filtered by kind, and files that failed on their length can be checked: when the source really holds as much video as the converted file had (only its header is wrong), it is converted again and accepted. Sidecar + plugin (rebuild, Reload plugins).

## 0.262.4
- **Calendar: a dismissed card no longer reappears for a while** (an outdated reading of the month was drawn over the change). Plugin only.

## 0.262.3
- **A discarded wrong upgrade download leaves the upgrade "wanted" instead of "grabbed"** (which refused every further search). Blocked releases are kept; stuck entries are repaired at start-up. Sidecar + plugin (rebuild, Reload plugins).

## 0.262.2
- **Import failed: "File is correct" and "Re-check fingerprints" work for upgrade downloads.** The question before replacing names both files (resolution, length, size) and warns when the new one is shorter; the old file goes to the recycle bin, the scene keeps rating, markers and history. Sidecar + plugin (rebuild, Reload plugins).

## 0.262.1
- **Import failed: the scene a wrong file turned out to be is shown with its studio and its name links to the scene at the provider.** An older check needs "Check again" once. Sidecar + plugin (rebuild, Reload plugins).

## 0.262.0
- **Torrents (from AnonTester's fork, 0.261.2 + 0.262.0):** a torrent removed by hand in the download client is noticed at once (Activity shows "removed from the download client" instead of "waiting for import", the Stuck list and History follow within seconds), and Activity > Stuck gets a "Dismiss" button on every torrent row (the torrent goes from the client, nothing is searched again, nothing is blocked). Plugin + sidecar (rebuild, Reload plugins).

## 0.261.1
- **`/dashboard/calendar?vr=` filters VR / flat scenes now.** Sidecar (rebuild).

## 0.261.0
- **Read-only endpoints for a dashboard: `GET /dashboard/activity`** (counts + short lists of downloading, importing, needs review, failed) **and `GET /dashboard/calendar`** (release calendar in the shape of Radarr's / Sonarr's: days with items and a state per item). No data is changed, no URL or key is returned; like the whole sidecar API they need no key, so LAN / Docker network only. Sidecar (rebuild).

## 0.260.18
- **Import failed: "Use for that scene" also works for a scene that is on no list and not in the library** (e.g. one deleted by mistake). It is refused only when that scene already has a file or is on the upgrade list. Plugin + sidecar (rebuild, Reload plugins).

## 0.260.17
- **Import failed: the check button of a wrong file is an icon again** (magnifier, words as tooltip), like the other buttons of the row. Plugin only.

## 0.260.16
- **Import failed: the check of a wrong file looks in three places and always leaves a verdict in the row.** (1) the provider's registered hashes, (2) our own known releases (same hashes), (3) the release name against the wishlist (a clue only, never placed automatically). Every check is stored and shown in the row, also an empty one ("no other scene is known ... the release name fits this scene, so this is probably an encode nobody has registered"). The magnifier icon became a text button. "Fix wrong download" uses the stored verdict. Plugin + sidecar (rebuild, Reload plugins).

## 0.260.15
- **"Fix wrong download" keeps the hashes and fetch data of the file it discards.** A wrong file that matches no known scene is recorded in `known_release` (hashes, length, size, how it was fetched) under the scene it was fetched for, with source `wrong`, before its Stash scene record is destroyed. Still only collected. Sidecar (rebuild).

## 0.260.14
- **"Fix wrong download" checks whether the "wrong" file is a scene you want.** Before the file is moved to the recycle bin and the download blocklisted, the stored answer (or a new lookup at the provider) tells which scene the file's hashes belong to; when that scene is on the wishlist or upgrade list nothing is discarded: the row says so, "Use for that scene" is offered (wishlist), and the Fix button turns into "Discard anyway" with a confirmation naming the scene. Other cases work as before. Plugin + sidecar (rebuild, Reload plugins).

## 0.260.13
- **A restart while a worker's finished encode is being checked no longer makes the worker encode the file again.** The sidecar now records the pending check on disk before it starts it and removes the record when it ends; after a restart the import run finds the record, sees the encoded file is still there and runs the check again instead of queueing the whole encode a second time. A record of another download, or whose encoded file is gone, is dropped. Sidecar (rebuild).

## 0.260.12
- **Rejecting one part of a split upload also rejects its other parts.** An exact blocklist entry now compares without a trailing part marker (`_part.2`, `pt2`, `cd1`, `disc 2`, `1of2`), so rejecting `..._part.1` no longer lets `..._part.2` come up next. Other encodes of the release are still not covered by an exact entry. At start-up the stored Needs-review candidates are checked against the scene's blocklist as well. Sidecar (rebuild).

## 0.260.11
- **A scene on the wishlist is marked as such in Missing from Catalog / New releases, and offers no second Add.** The row used to lose its Add button only when Whisparr knew the scene (Whisparr is only a backup now). A row whose release is on the wishlist now gets a blue badge "On wishlist" and "Search now" instead of Add / Add + search; right after a click on Add the row changes the same way. Plugin only (Reload plugins, hard reload).

## 0.260.10
- **Review: Identify Scene -- a scene with a wrong provider id can be corrected by its fingerprints in one step.** The fingerprint lookup is now also offered for a scene that carries a provider id: each exact match has the button "Use this for Scene, rename and move the file" -- the match's metadata and id replace the wrong ones, the scene leaves the Review list and the file is renamed / moved right away (fingerprint-verified Organize plan; if it cannot be organized the message says why). Matches that are already the scene's id or held by another local scene are disabled. Plugin + sidecar (rebuild, Reload plugins).

## 0.260.9
- **Needs review: a release of an unrelated studio is not offered.** The studio a release name starts with (the longest run of 1-4 leading words that is exactly a stash-box studio name) must be the scene's own studio, its parent or site, or a studio with the same parent; otherwise the candidate is set aside and the next best is chosen (stored candidates get the same check at start-up). Never decided, the candidate stays: names starting with a platform name (new setting `studio_platform_names`, a short default list, for all scenes), with a studio the stash-box does not know, or with one of the scene's performers; also failed lookups. Only the Needs-review choice, not the automatic grab. Switch `studio_gate_enabled`. Plugin + sidecar (rebuild, Reload plugins).

## 0.260.8
- **Needs review: an undated release name that is another scene's title is not offered.** The other-scene check only knew release names with a studio prefix and a date. Now a name without a date is checked by its title: the words left after the performers / studio and the quality tail are searched on the stash-box; when another scene (not the wanted one) has exactly that title and one of its performers or its studio is named in the release, the release counts as that scene's and is not offered (also removed from stored Needs-review candidates at start-up). A name containing the wanted scene's own title is never touched, a failing lookup keeps the candidate. Sidecar (rebuild).

## 0.260.7
- **Scenes with a year-only (or year-month) date get the last-resort resolutions too.** The setting that accepts 2160p / SD releases for older scenes read the scene date only as a full day; a catalogue entry dated just "2007" counted as having no date, so those resolutions were never offered for it. A year now counts as its last day, a year-month as the last day of the month. Sidecar (rebuild) + version in the plugin.

## 0.260.6
- **A poor download is kept when the scene has no file yet.** A download from a release name without a resolution that turned out to be outside the quality profile (e.g. 480p) used to go to the recycle bin and the scene back on the wishlist. Now the file is only thrown away when Stash already holds that scene (a duplicate that adds nothing). If the library has no file for the scene, the file is imported as usual and, with a cutoff set in the quality profile, the next library check lists it as "below cutoff" for the upgrade search. A failed library lookup also keeps the file. Sidecar (rebuild) + version in the plugin.

## 0.260.5
- **A failed download blocks only its own release name, and "all blocklisted" is no longer called a quality problem.** Case: "Pussy Can Make You Rich" showed "results found, none matched quality/VR" although a fitting 1080p release existed. Cause: an earlier download of the same scene (`...XviD-iPT.Team`) failed in SABnzbd ("Aborted, cannot be completed"), and a failed download was put on the scene's blocklist as a plain entry, which also blocks every other encode of the release name (identity cut at "XXX") -- so all eight 1080p / 2160p results were refused as "blocklisted". Now a failed download is blocked as an exact entry (that upload failed, others may be fine), and at start-up the old entries are repaired once (idempotent): a plain entry whose History says "Download failed in ...: <title>" and that was never rejected by hand becomes an exact entry (History says so). New search result `all_blocklisted` ("results found, but all of them are on this scene's blocklist (or belong to another scene)") when every release that fits the scene was refused before, instead of "none matched quality/VR". Plugin + sidecar (rebuild, Reload plugins). Test `scripts/test_failed_blocklist.py`.

## 0.260.4
- **"Grab anyway" also overrides the daily grab limit.** The same button now appears when a hand-picked release is refused with "the daily grab limit is reached (setting max_grabs_per_day)": after a confirmation it is sent anyway (usenet and torrent) and still counts towards the day's total. The limit itself is unchanged (Settings > max_grabs_per_day, default 30); automatic grabs keep obeying it. Plugin + sidecar (rebuild, Reload plugins).

## 0.260.3
- **"Grab anyway" overrides the duplicate protection.** A release picked by hand in the manual search was refused ("not grabbed: duplicate download") when SABnzbd had it in its history or Archive, it had failed twice, or this program had downloaded it before -- e.g. a release marked as wrong by mistake. The refusal now says why (the text of the Releases list) and offers a **Grab anyway** button: after a confirmation the release leaves the scene's blocklist, its earlier SABnzbd history / Archive entries are removed (so SABnzbd's own "Duplicate NZB" check does not fail it again) and it is sent. A release that is in the SABnzbd queue right now is still refused. Also on the Stuck torrent search. Plugin + sidecar (rebuild, Reload plugins). Test `scripts/test_force_grab.py`.

## 0.260.2
- **Known releases also keep how they were fetched.** Every grab now records the candidate (indexer, protocol, download / info URL, size, torrent extras) in a table of its own (`grab_info`; the URL can carry an indexer API key, so it is not a column of the release rows that go to the browser). When a release is added to `known_release` (verified import, or a mismatch that identifies another scene) the indexer, protocol, URLs and release size are stored with it. Still only collected; nothing reads it yet. Releases grabbed before this version have no such data. Sidecar only (rebuild).

## 0.260.1
- **Known releases are collected (nothing reads them yet).** New table `known_release`: release name + oshash / phash / md5 / length / size of the file + the scene it belongs to. Written at a verified import (the downloaded release is that scene's) and when a fingerprint mismatch finds that the wrong file is another scene (the wrong release is THAT scene's, also when we are not looking for it). Base for "do we already know a release of this scene?" before an indexer is asked. Collecting never fails an import. Sidecar only (rebuild).

## 0.260.0
- **Import failed: the wrong file is identified, and can be used for the scene it really is.** When a download fails the fingerprint check, the sidecar now asks the provider which scene the file's hashes are registered at (`find_scenes_by_fingerprints`, hashes only) and stores the answer on the release (new column `mismatch_found`; the History says it too). The Import-failed row shows "The file is the scene X -- which is on your wishlist / upgrade list / not one you are looking for"; older rows get a "Which scene is it?" button. For a **wishlist** scene a new button "Use for that scene" tags the file with that scene's metadata, counts it as imported, renames and moves it to the naming scheme (the Organize library plan, fingerprint-verified), blocklists the wrong download for the original scene and puts that scene back on the wishlist. Nothing is deleted. Upgrade-list scenes are only shown (not placed). "Fix wrong download" is unchanged (and clears the stored answer); the blocklist is never touched for old cases. Plugin + sidecar (rebuild, Reload plugins). New test `scripts/test_wrong_file.py`.

## 0.259.2
- **Needs review: a release dated more than a year from the scene is not offered.** Case: "Break Up With Your Girlfriend" (2026-10-29) was offered "<Site>.25.05.31.<three performers>.Bridesmaids.Threesome...". The date was read correctly (2025-05-31); the date rule (within 45 days) only applied to single-performer scenes, and with several performers naming all of them was enough. Now every review candidate whose name carries a date more than 365 days from the scene's is dropped (studios' dates are weeks off, not years). The start-up sweep removes stored candidates of that kind too (History: "dated more than a year from the scene"). Sidecar only (rebuild).

## 0.259.1
- **Other-scene check: fewer StashDB lookups.** A release that carries the scene's parent studio or site name (with the scene's own day) is now treated as our own side like the scene's studio itself: no lookup, the normal rules decide. Child-studio / parent-studio candidates are never removed by this check. Sidecar only (rebuild).

## 0.259.0
- **Releases that belong to another scene are no longer offered (Needs review) or grabbed.** Case: the scene "Tight and Fresh Anal Newbie" (another studio, 2013-01-25, one performer) was offered "MyDadsHotGirlfriend.13.02.08.<Performer>.XXX.1080p": it names the performer and the date is only 14 days away, but StashDB has a scene of that studio dated exactly 2013-02-08 with this performer in the cast -- the release is that scene. New check (`api/other_scene_check.py`): a release name that carries a studio and a date and names one of the scene's performers is looked up on StashDB (studio search by the name's spelling, then the studio's scenes of that day); when one of them is not our scene and one of its cast is named in the release, the name counts as "belongs to another scene" (verdict `other_scene` in the search log, same list as the names other scenes already hold). Our own studio and day are left to the normal rules; a failed or empty lookup never removes a candidate; every studio + day is asked once per 6 h (at most 8 pairs per search). StashDB only.
- **The stored Needs-review candidates are cleaned once at start-up** with the same check (the scene's search result becomes "title mismatch only", the History says why). Upgrade candidates are not swept. New `StashDBClient.find_scenes_on_date`, test `scripts/test_other_scene_check.py`. The sidecar needs a rebuild.

## 0.258.9
- **Userscript: "dismissed" has its own colour.** A scene dismissed in StashReleaseManager showed the same grey as a scene the sidecar does not know at all. Dismissed is amber now (bar border, chip dot, tooltip unchanged); grey / no colour still means "not known". The script version is 0.258.9 (the sidecar serves it from the image: rebuild, then update the script in Violentmonkey).

## 0.258.8
- **Convert: the "Converting now" line stays short.** With many files waiting for the finishing step (it runs one file at a time and waits while Stash is busy, 60+ rows happened) the line listed every one of them. Now it names the running files and the three that have waited longest, then "and N more finishing"; "show" still opens the full list. Plugin only.

## 0.258.7
- **Convert: a source that is shorter than its header says can be converted against its real length.** Some old files promise more length than they hold; the check after the conversion then refused a correct result. New `POST /maintenance/convert/accept-length` (`items`: id + seconds) queues such a row again and checks the converted file against that length. No button on the page yet.
- KDE widget: the "started by hand in a terminal" notice no longer shows while the service is only restarting.

## 0.258.6
(Takeover of AnonTester's fork: his 0.258.3 - 0.258.5, applied together as 0.258.6 because our own 0.258.3 (the cover fix below) already carried that number; his entries follow unchanged.)
## 0.258.5
- **Fix: the Last search and Search… windows keep their height while the results are filtered or paged**, so the window no longer shrinks and grows (and moves the filter box away from the mouse). It still grows when more room is needed. Plugin only.

## 0.258.4
- **Release sizes in the Last search list, the manual search and the review rows show MB below 1 GB** ("90 MB" instead of "0.09 GB"); from 1 GB it stays GB with two decimals. Plugin only.

## 0.258.3
- **Fix: "Grab" in the Last search list and in the manual search disappears once the result is grabbed**, so it cannot be clicked again (it only added the text "grabbed" and left the button).
- **Fix: a release name with 540p (also 576p, 360p) is taken for the 480p class** instead of "no resolution", which showed "~480p (estimated)" and ranked it behind named ones. The list shows "480p (540p in the name)". 540p is not a class of its own: the quality profile's lowest class is 480p (Whisparr's too), and every standard-definition height counts as it.

## 0.258.3
- **Fix: covers of ThePornDB movies and scenes were missing** (e.g. Activity > Import failed). The helper that turns Stash's own picture links into relative ones also shortened ThePornDB's CDN links (same path start `/scene/...`), so the picture was requested from the Stash server. Only Stash's own link form is shortened now. Plugin only.

## 0.258.2
- **The plugin package now contains the `icons/` folder** (the packaging step had left it out). Packaging only.

## 0.258.1
- **Fix: the plugin file lacked the `assets: /icons` entry of 0.257.0**, so the Release Manager icon files were not served. Restored.

## 0.258.0
- **KDE widget: queue mode, and the last result fades.** (a) A finished encode ("Last: ... done") disappears from the widget after 20 s (a failure stays until the next job). (b) New switch "Work through the whole Convert list (queue)": while it is on, the worker takes the next *wanted* row of Maintenance > Convert whenever nothing is queued, one after the other (failed and dismissed rows are never taken). The switch is the file `~/.config/srm-encode-worker/auto-queue`. Sidecar: `GET /encode-worker/next?auto=1`; the sidecar needs a rebuild for this.

## 0.257.0
(Contributed by AnonTester from his fork: 0.253.19 - 0.257.0, taken over together; his entries follow unchanged.)
- **Release Manager icon**: the pages show it as the browser tab icon (SVG favicon, 256 px PNG as Apple touch icon, a manifest for "add to home screen" on Android) while one is open, and in front of the "Release Manager" title. The icon and the title link back to the main page (the header keeps its height), and "Sidecar" in the version info opens the project page on GitHub. The Violentmonkey userscript shows the icon too (`@icon`; script version 0.257.0, served by the sidecar).

## 0.256.2
- **The safety check's "Check again" button on Settings > Import & Naming shows its text** again (it was only a clipboard icon). Plugin only.

## 0.256.1
- **Studio logos that are SVG files are cached too.** ffmpeg cannot read SVG, so about one studio logo in five (StashDB serves many as SVG) was not cached and fell back to the stash-box's own address. An SVG is now kept as it is (up to 512 KB) and shown from the cache; the type is recognised from the file itself.

## 0.256.0
- **Performer pictures and studio logos are cached, scaled and replaced by Stash's own, like the scene covers.** They were loaded straight from the stash-box's CDN (Search page > Performers / Studios), unscaled, uncached and, on an https page, exposed to mixed content. Now: a performer or studio that is in Stash shows Stash's picture (a Stash entry that only has Stash's placeholder keeps showing the stash-box picture); any other gets the stash-box picture fetched once by the sidecar, scaled (performers 240 px wide, studio logos fitted into 256 px and kept as PNG so a transparent logo stays transparent) and kept under `/data/covers`, delivered through the plugin's normal calls. The Search page's scene cards use the same path (Stash's screenshot for a scene in the library).
- The sidecar never takes a picture address from the browser: it uses the addresses the stash-box sent with the search results (kept 30 days in a small table) or asks the stash-box for that one item. Performer and studio pictures nobody looked at for 30 days are removed by the daily sweep; the scene covers of 0.254.0 moved to `covers/scene/`.
- New `POST /covers` (`kind`: scene, performer, studio); plugin backend mode `covers`; `/releases/covers` stays for scenes.

## 0.255.1
- **Pictures load the same way behind a reverse proxy as on the direct address.** Reviewed every place the plugin loads a cover, a logo or an icon: Stash's own pictures are always loaded from the address the page was opened with, the cached scene covers and the Whisparr / action icons are inline data (no address at all), and the browser never needs the sidecar's own address for a picture. Two gaps closed: (1) the saved cover of a deleted group (Movies wishlist suggestions) was loaded straight from the sidecar's address, which an https page cannot do; it now comes through the plugin's normal calls like the scene covers. (2) A picture address from a provider that starts with `http://` (movie posters, the Search page's cards, a scene's fallback image) is loaded as `https://` on an https page instead of being blocked as mixed content.
- New `GET /films/{id}/seed-cover-data`; plugin backend mode `films_seed_cover`.

## 0.255.0
- **Settings > Connections is one page again, with the overview as the page.** The four sub-tabs are gone. The overview (Stash, the stash-boxes, the download clients, Prowlarr, Whisparr: what each points to and whether it answers) is the main page; **Edit / Set up** and the **Add** buttons open the connection's settings in a window (Stash, StashDB, ThePornDB, an added stash-box, a download client with its folder pair and Check, Prowlarr, Whisparr), Remove is in that window too. Closing the window refreshes the overview.
- Under the overview, **More settings**: Update keys from Stash (and the import of the other stash-boxes, only when there is something to import), the **torrent option "after seeding"** (one global setting for all torrent clients, shown only while a qBittorrent client exists), the SABnzbd history lookup (only with a SABnzbd client) and what is set for Whisparr (quality profiles, safety sweep, blocklist sync, import status; greyed out under "No Whisparr").
- Plugin only; the setup guide is unchanged.

## 0.254.1
- **The same grid layout on every Settings tab** (General, Search & Quality, Import & Naming, Jobs, and the setup guide): label in one column, the field in the next, its Save button and "saved" text right behind it, the hint of a setting under the field. Number, date and drop-down fields are only as wide as they need, paths and the naming formats are wide (the Movie File Format field was cut off), checkbox settings keep their Save next to them; on a narrow screen label and field stack. Sections have the same spacing everywhere. Plugin only.
- The Movie search settings had one long label holding two fields ("New movies (released within the last [60] days ... after (days): [1]"); they are two rows now.
- The naming preview no longer shows a stray line "null" under the examples.

## 0.254.0
- **Every scene row has a cover again** (Releases > On Wishlist / Imported / Dismissed / Added late, the Calendar, the Studio and Performer panels, Activity > Downloading & importing / Imported / Wishlist). Until now a cover was only drawn while the release row still held the stash-box's image address, and that address was deleted as soon as the scene was in Stash (to keep the database small): upgrades, backlog additions and everything imported showed no cover. Pages are paged now, so the cover loads that this was meant to avoid are no longer a problem.
- **Where the cover comes from:** a scene that is in Stash shows Stash's own cover. Any other scene shows its stash-box cover (StashDB, ThePornDB, an added stash-box), which the sidecar fetches once, cuts to a small JPEG (320 px wide, about 10-20 KB) and keeps under `/data/covers`; the browser gets it through the plugin's normal calls, so it works on an https Stash page too. As soon as the scene is in Stash the cached copy is deleted; copies of scenes without a release row are swept daily. A scene whose stash-box has no image (or blocks it) is asked about again after a day, not on every view.
- New `POST /releases/covers`; plugin backend mode `releases_covers`.

## 0.253.19
- **A torrent in qBittorrent's error state now says why** (Activity > Downloading & importing, and the History line). qBittorrent only gives the reason in its log, so the monitor reads it from there: "qBittorrent cannot write to <folder> (permission denied) -- give the qBittorrent user write access to that folder, then resume the torrent"; likewise for a full disk, a read-only folder or any other file error. Before, every case read "qBittorrent reports an error for this torrent". When the log has nothing (qBittorrent was restarted), the note points at Tools > Log. Sidecar only.

## 0.253.18
- **The open / closed state of the filter panel and of the Catalog tools is remembered** in the browser, like the other panels. Plugin only.

## 0.253.17
- **The top of Missing from Catalog is one line:** "Catalog v", what is loaded and when it was checked, and "12 of 16 need attention" on the right. The date window, the years (small switchable fields) and the load buttons fold open under it; open from the start only while no year is loaded yet. Plugin only.

## 0.253.16
- **Scenes Whisparr already tracks but that are not on the wishlist** now have **Add** and the Whisparr logo as their search button (before: only a teal "Search now"). Cards that are on the wishlist keep their buttons.
- **The bulk buttons follow the rows' rule:** Add n / Add + search n act on the selected scenes the row offers them for; the button shows that number, its tooltip the rest, and the notice after the run how many were skipped. Scenes on the wishlist get only Dismiss in the bar. Plugin only.

## 0.253.15
- **A selection can do in bulk what one row does alone:** on the lists whose rows have Add / Add + search / Dismiss, the bar offers **Add n**, **Add + search n** and **Dismiss n** for a selection (nothing with an empty selection); scenes are sent one after the other with the same question first.
- **One Dismiss button:** the bar's Dismiss, the classic bar, the Calendar's "Dismiss N shown" and the movies use the row's outline-red Dismiss.
- Sidecar: "Select all N matching" now carries one watched entity per scene (needed to add scenes that are not on the page).

## 0.253.14
- **No "Add/Search" without a selection** (Missing from Catalog), just like Dismiss: the button shows only while something is selected; "everything that can be added" is **Select all N that can be added** in the arrow menu. Plugin only.

## 0.253.13
- **"Add/Search all" is part of the selection bar** (Studio / Performer > Missing from Catalog): with nothing selected "Add/Search all 12", with a selection "Add/Search n" (the selected scenes that can be added), next to Dismiss. Plugin only.

## 0.253.12
- **The selection bar, as in a mail list.** No Dismiss buttons while nothing is selected. A tick box (empty / some / whole page) with an arrow; the arrow opens *Select this page / Select all N matching / Clear selection*. With a selection the same row shows "n selected", **Dismiss n** (asks first, one Undo) and a clear x. The Releases > New releases List has the same bar with a tick box per row. The old bar comes back with `localStorage.setItem('srw:bulk-bar', 'classic')` (then reload).
- The source chips of the filter bar are gone again (a "Source" chip shows only while a source is switched off).

## 0.253.11
- **Filter bar: no doubled x, and the sources are always shown.** The "clear all" button is an eraser (no second x next to the chips); the sources a list shows are chips too (x = switch one off, the last one stays). Plugin only.

## 0.253.10
- **The active filters stand in row 1 of the filter bar**, right behind the funnel.
- **"Select this page" and the Dismiss buttons have one place on every list: directly under the filter bar, left-aligned, in the same row as the page selector.** Plugin only.

## 0.253.9
- **Every field of the Studio / Performer page's Releases tab takes the plugin's field colors** (the "Date window" fields had a fixed dark grey of their own). Plugin only.

## 0.253.8
- **"Show dismissed" on Missing from Catalog too** (Studio / Performer page), in the filter panel under "Also show". The dismissed releases are listed with the others, marked, with Restore; nothing is added, searched or counted for them.
- **Restore goes back to where the release came from.** The database keeps the status a release had before it was dismissed; a Restore from a "Show dismissed" list puts a Missing-from-Catalog release back there and a new release back on New releases (one dismissed before this version comes back as new). Needs the sidecar rebuild.
- **The same field colors everywhere.** Fields (drop-downs, text, date, search, password; filter bars, settings, dialogs) follow Stash's secondary-button palette instead of the white colors of a measured form field, on every page of the plugin and on the Studio / Performer page.

## 0.253.7
- **Filter bar: an arrow on the funnel and the right colors.** The funnel shows an arrow like a drop-down (down = closed, up = open); the drop-downs, date fields and search field in the bar use the bar's own dark colors instead of white field colors. Plugin only.

## 0.253.6
- **One filter bar for every list.** Every list that filters by more than a search text now has the same two-tier bar: search, two small icon switches (also search the description / the tags), a funnel that opens the other filters in groups (Presets / What / When / Source / Also show), a clear button, and the active filters as chips under the bar. Lists with only a search field are unchanged.
- **"Show dismissed"** (group "Also show") on the Studio / Performer New releases list and on Releases > New releases > List: dismissed releases are marked and have Restore.
- **Calendar: a badge on every day with dismissed releases.** A click opens the List view for that day with "Show dismissed" on and the calendar's own filter. Plugin only.

## 0.253.5
- **"Show dismissed" on the Studio / Performer page.** A release you dismissed disappeared from "New releases" and looked as if it had never been loaded. A tick box "Show dismissed" above the list (always there, also when the list is empty) adds the dismissed releases: marked "Dismissed", dimmed, with a Restore button instead of Add / Dismiss; they are left out of the bulk Dismiss. The Releases page already had its Dismissed tab. Plugin only.

## 0.253.4 (with 0.250.8 - 0.253.3; commits by AnonTester)
- The two number fields of an added stash-box (query delay, favorites sync interval) are on separate lines.
- The buttons in the connection forms have a gap: Save / Check connection / Test connection / Reset no longer touch each other, and "Remove connection" sits clear of the buttons above it.

## 0.253.3
- The priority field of a download client is only as wide as its number (it kept the width of a field with a placeholder).

## 0.253.2
- **Connection forms are laid out as a grid.** In Settings > Connections and in the setup guide every label sits in one column and its field in the next; a number field (priority, intervals, delays) is only as wide as a number instead of as long as the URL box; check boxes keep their inline look; on a narrow screen label and field stack.
- **"Torrents: after seeding" and "SABnzbd history lookup" only show when such a client exists.** The torrent option needs a qBittorrent client, the history lookup a SABnzbd client; they appear and disappear as clients are added or removed.

## 0.253.1
- **Connections > Overview keeps its status for 10 minutes.** The services are asked once; opening the tab again shows the kept result ("checked 3 min ago"). It is dropped when a setting, a download client or a stash-box is saved, added or removed (or keys are taken over from Stash), and "Check again" asks anyway. The kept result lives in the browser, so a reload does not ask again either.
- **Edit on the overview scrolls to the connection.** It opens the tab, scrolls to that stash-box, download client, Prowlarr or Whisparr box and flashes it for a moment, instead of only switching the tab.
- **The add buttons and the options moved to the top of the tabs.** Stash-boxes: "Add a stash-box…" and "Update keys from Stash" (the import block, when there is something to import) first, the stash-boxes below. Download clients: "Add a download client…", "Torrents: after seeding" and the SABnzbd history lookup first, then "Your download clients".

## 0.253.0
- **Settings > Connections is organised in tabs.** The long stack of boxes is split into **Overview**, **Stash-boxes** (StashDB, ThePornDB, the stash-boxes you added), **Download clients** and **Search & Whisparr** (Prowlarr, Whisparr). The Overview opens first and lists every connection with its address and whether it answers (green / amber / red; a download client also shows its completed-folder check), an **Edit** button that opens the connection's tab and buttons to add a stash-box, a download client or Prowlarr / Whisparr (they switch to the tab and open the add form). The keys are never shown there.
- **Download clients: each client's settings are open under its line** (the folder pair, the check result), not behind an "Edit" button; the form for a new client is folded away behind "Add a download client…", and the new-stash-box form behind "Add a stash-box…". A client is checked when the tab opens.
- A small "Update keys from Stash" button stays on the Stash-boxes tab while the big import block is hidden (0.252.1).

## 0.252.1
- **"Stash-boxes in your Stash" only shows when there is something to import.** The block (and its buttons "Update keys from Stash" / "Read Stash again") was always there, also when Stash has no other stash-box or every one is set up here already ("there are no further ones to add"). It is hidden then; it stays for a stash-box that can be added, for one that has no API key in Stash (it needs you), and when Stash's configuration could not be read (so you see why). The setup guide's "Other stash-boxes" step says in one line that there is nothing to add.

## 0.252.0
- **The completed-downloads folder of a download client is required, and it is checked.** A finished torrent that the sidecar cannot find (the client calls its folder `/downloads/complete`, the sidecar has it as `/downloads`) used to wait for import for ever; 0.250.9 made the error visible, this makes it findable at set-up. The labels now say what the folder is ("Completed downloads folder, as the client calls it" / "as this program sees it") and that it is required, in the download client form, in Settings > File Import and in the setup guide's Downloads step (which showed no folder fields before; they are shown now for every client). "Check" and "Test connection" ask the client (qBittorrent: the category's or the default save path; SABnzbd: its complete folder) and tell whether the folder can be seen from here, or why not, with both paths. Nothing is blocked: a pair left empty still works where the client and the sidecar use the same path.

## 0.251.0
- **Userscript: a scene Stash already has can be sent as an upgrade.** The two send buttons were switched off as soon as Stash had any file for the scene, so a preview (7 minutes of a 27-minute scene) or a low-resolution copy could not be put on the wishlist from StashDB's page. They are on now: for a scene Stash has, "Send to wishlist" and "Send and search now" put it on the upgrade list (the same as "Re-add" on the Search page): a better release replaces the file after a verified download, the old file goes to the recycle bin. The pop-up says it was sent as an upgrade; a scene that is on the wishlist already keeps its send button off. The server side is the new `replace` flag of `POST /userscript/wishlist`. Update the script in your userscript manager afterwards.

## 0.250.9
- **A finished torrent that the import cannot find says why.** When the download client calls its folder by a path the sidecar does not have (the folder pair under the client's settings is empty or wrong, e.g. the client says `/downloads/complete/...` while the sidecar mounts that folder as `/downloads`), the download showed "Download complete - waiting for import" for ever and History only said "Downloaded file not found - retrying automatically". The import error now names both paths and points to the download client's folder pair, History carries it in its details, and Activity / Releases show it in amber on the waiting download.

## 0.250.8
- **Fix: upgrades moved to the wishlist ended up under "Imported" without being searched.** The pre-grab library check of the indexer search (a scene Stash already has is marked imported instead of searched) did not know about upgrades: every scene on the wishlist that replaces a library file is in the library by definition, so the next search run marked it imported, took it off the wishlist and dropped its cover. Upgrade rows are now left out of that check (a scene that is being upgraded is searched, held to the upgrade rules). Rows that were marked imported by mistake (an upgrade still on the wishlist, nothing downloaded for it) go back on the wishlist at the next search run.

## 0.250.7 (with 0.250.6)
- **A release posted before the scene existed is no longer taken for it.** Some studios give every new episode the same title, and the release names carry no date, so old posts of other episodes matched a brand-new scene and several wrong downloads came in. Every automatic search now sets aside a result whose indexer age is more than 14 days older than the scene's release date; the search log shows it as "posted before the scene was released (another scene)". No full date or no age = nothing changes. Manual search is unaffected.
- **Fix: a moved file that Stash never scanned stayed "verifying" for ever.** If Stash was restarted right after a file was moved into the library, the scan job was lost. The 15-minute retry now asks Stash about every still-pending file and starts one new scan for those it does not know (at most once per file and 20 minutes).

## 0.250.5 (with 0.250.4)
- **Bulk Dismiss: choose single rows.** Every list with "Dismiss N on this page" / "Dismiss all N matching" now has a tick box in front of each row and a "select this page" box in its bar. Filter, tick what you want (or "select this page" / "Select all N matching"), take single rows out again, then "Dismiss n selected" takes exactly those. The selection stays while you turn pages, "Clear selection" empties it, and one Undo puts everything back. Same on the Studio / Performer page (New releases, Missing from Catalog), On Wishlist, Added late, Activity, the new movies and the Maintenance findings lists. 0.250.5 fixes the row layout around the new tick box.

## 0.250.3
- **Fix: "Bulk dismiss failed: HTTP 422 ... Field required".** The new "Dismiss N on this page" / "Dismiss all N matching" of the release lists (0.250.0) was refused by the sidecar because its request asked for a field the page does not send. The sidecar now accepts exactly what the page sends. Needs a rebuild of the container.

## 0.250.2 (with 0.250.0 - 0.250.1)
- **Lists keep their state; no page reloads after a Dismiss.** The Studio / Performer page's *New releases* and *Missing from Catalog*, the Releases page's sections (*On Wishlist*, *Imported*, *Dismissed*, *Added late*), Activity and the Movies lists keep what they showed: a page already read appears at once and is re-read quietly behind it; a Dismiss takes the row out of the shown list without any request, and the counts follow. Activity no longer rebuilds itself when the sidecar announces the change you just made (filters, page numbers and open panels stay). A clicked row shows "Dismissing..." / "Adding..." until the answer is in.
- **"Dismiss N on this page" and "Dismiss all N matching"** on every list that has a pager, a filter bar and a Dismiss per row: the Studio / Performer page (New releases, Missing from Catalog), On Wishlist, Added late, Activity (Stuck, Source file missing), the new movies, and the Maintenance findings lists (Fingerprint check, VR check, Duration mismatch, Compare groups). "All matching" only while a filter narrows the list; both ask first; one Undo puts everything back to its own status.
- **Fix: the Activity page could fail to draw** while a scene dated today or yesterday was on the wishlist (a missing `await`).

## 0.249.16
- **Calendar: a day opened with "+N more" stays open** after a Dismiss or Add to Wishlist inside it (the day is redrawn so the next card moves up; opened days are remembered now).

## 0.249.15
- **Fix: VR scenes shown under "Non-VR".** A scene's VR flag is set from the provider's "Virtual Reality" tag when the scan finds it, but editors often add that tag hours later. The tags were read again later, the flag was not, so the VR / Non-VR filters and the VR quality rules treated such a scene as flat. The flag now follows a later tag, and the database sets it once at start-up for the scenes that already carry the tag.

## 0.249.14 (with 0.249.5 - 0.249.13)
- **Fix: a film's scene with a provider id is no longer moved out of the film folders.** A scene in exactly one group whose file already lies in a film folder stayed a "normal" scene when it carried a StashDB / ThePornDB id, so marking it Organized moved the file to `scenes/<Studio>/...`. It now stays a film scene (planned with the movie templates), id or not.
- **Maintenance > Convert shows what happens.** After a click on Convert the row moves to *Queued / running*, where it shows the status with percent and minutes left; a line above the list tells what is converting right now. The finishing phase names its step ("checking the converted file", "Stash scans the converted file - 40 %", "joining ... to the scene", "moving the old file to the recycle bin") with the running time.
- **Releases > Calendar is faster and keeps its data.** A card that is dismissed or added to the wishlist changes in place instead of rebuilding the page; the month's data is kept (the last 12 months show at once) and re-read quietly when the clicking pauses, with a light query that carries only what decides a card's look. A clicked card shows "Adding..." / "Dismissing..." at once, also after a redraw. A failed dismiss keeps the card.
- **Fix: "Adding failed ... HTTP 500" when several releases were added in a row.** The hand-off read Whisparr's whole studio list once per click, at the same time; Whisparr answered all of them slowly and they ran into the time limit. Only one read runs at a time now, the limit is longer, and any other failure shows its real reason instead of "Internal Server Error".

## 0.249.4 (with 0.247.0 - 0.249.3)
- **Protection against indexer bans (new RSS rules of a big Usenet indexer).** The RSS pull interval has a floor of **10 minutes** (setting range 10-1440; the loop itself never ticks faster). New setting **result categories**: Settings > Indexer search has a tick box per category (DVD, SD, HD, UHD, VR, Creator, JAV, Pack, Imageset, Other); a ticked category is searched, an unticked one is dropped from every result list (automatic search, RSS pull, film search, manual search, Prowlarr and direct Newznab indexers alike). Default: Pack and Imageset off, everything else on. Results without categories are kept.
- **New: Maintenance > Untitled & unorganized.** Tab 1 lists scenes without a title (Stash shows them as "Scene <number>") that have no provider id yet, with the tools of *Unidentified scenes* (exact fingerprint check as a dry run, assigning the clear matches, Identify Scene, parking in _UNMATCHED, playing). Tab 2 lists scenes that **have** a StashDB / ThePornDB (or other stash-box) id but are **not marked Organized**: kept list (opens at once, "Reload" asks Stash again, follows changes made in Stash through the Organized hook), the normal filter bar (search incl. description and tags, date range, providers), tick boxes with "select this page" / "select all N matching", and a menu badge. **Mark organized...** first shows a **preview**: the file's path now and after (with the Organized hook on, Stash renames / moves the file when a scene is marked), or why it stays; nothing is written by the preview. Up to 200 scenes at a time, one confirmation.

## 0.246.16 (with 0.246.13 - 0.246.15)
- **Scenes dated today or yesterday are not "Stuck" yet.** Indexers often post a release hours (sometimes a day) after its date, so "nothing found" right after the hand-off is normal. Such a scene stays on the Releases page's wishlist and is searched as usual; the Stuck tab says how many are left out, and "Search all stuck" skips them. From the day after tomorrow it counts as stuck. The rule goes by the scene's date, not by when it reached the wishlist.
- **"Not this one" blocks only that file.** Rejecting a possible match (Needs review) used to block every other encode of the same release too (720p / 1080p / 2160p / x265); rejecting a 480p copy could leave a scene stuck although better encodes were listed. Now only the rejected file is blocked (Undo removes it as well). Existing entries stay as they are.
- **Live updates for search results.** A search that changed a scene's result or found a possible match did not reach the open Activity page until you reloaded it. A changed result or candidate is pushed now (an unchanged one is not, so a scan does not reload every page).
- **Progress for the check of a finished re-encode.** The check (the sidecar reads the encoded file through once; minutes on a NAS) shows "Checking the re-encoded file - 43%, 2 min left, running 5 min" instead of a frozen "100%".

## 0.246.12 (with 0.246.11)
- **Userscript: feedback pop-up.** A short pop-up in the bottom right corner tells you whether the hand-off to the sidecar worked ("added to the wishlist", "searching now", "already on the wishlist", "Stash already has this scene", "added to / removed from the watchlist") or failed (in red, with the reason, and it stays longer). Update the script in your userscript manager afterwards.
- **Fix: the number on the Activity tab could be higher than its list.** A "download finished" note of a release that had been sent back to searching was never cleared and counted as a running import until the container restarted. Such notes are now dropped.

## 0.246.10 (with 0.246.3 - 0.246.9)
- **Shared fingerprints, refined.** The provider's lookup by picture hash (PHASH) is a **similarity** search with a few bits of tolerance, so it also returns scenes that are other videos with the same frame layout (VR scenes, black intros ...). Only scenes that have an **exactly equal** hash registered (OSHASH, or PHASH at distance 0) now count as owners of a file's fingerprint; the similar-only ones are set aside, listed in a fold-away note per row, and no longer make a file "ambiguous". A real wrong submission at the provider (someone's exact hashes on an unrelated scene) stays listed. A new scan settles the rows that are fine now.
- **Download verification** leaves a hint in History (and a row on the list) when a verified download's fingerprint is registered at several scenes and the length does not single the scene out; the import is not stopped.
- **List improvements:** the button **Confirm the harmless ones** (tag fits the length, all other fitting scenes belong to the same studio, the file already sits in that studio's folder, the title is the tag's), **Play in Stash at the top** of every row plus **Show frames from the file**, the provider scene names are links to the stash-box page (also on the Fingerprint check page), the tagged scene is highlighted, scene and group links open in a new tab, and the "Use this scene" confirmation can be clicked again (it lay under the next row). Needs the container rebuild for the verification changes; the rest is plugin only.

## 0.246.2 (with 0.246.0 - 0.246.1)
- **Fix: a fingerprint that is registered at several provider scenes no longer counts as proof.** Fingerprints are crowd-sourced, and when the same footage is released twice (another site re-sells it) the same hash sits on two or more scenes of the provider. A file used to count as "verified" as soon as the scene it is tagged with was among them, so a file could be planned for the wrong studio folder. Now the **length** decides (6 % tolerance): the tag is trusted only when the provider's length for it fits the file and no other candidate fits too. Otherwise the file is "ambiguous": Organize library and the Organized hook put it under "needs check" with the reason, Import folder does not trust it, the Fingerprint check lists it under "Needs manual review" with the reason and the candidates, and "Check" / "Re-check fingerprints" say so. A verified download whose fingerprint is not unique leaves a hint in History.
- **New: Organize library > Shared fingerprints.** The list of those scenes (kept in the database until each is settled): the file's length and every provider scene it is registered at (studio, title, date, length, chips "length fits the file", "same title as your scene", "tagged now"). Per scene: "Use this scene" (the scene gets that provider scene's id and metadata after its state is saved; rename / move afterwards under "Scenes by studio"), "Tag is right" (not listed again) or "Dismiss". "Scan the library" looks up every tagged scene once and settles rows that are fine now. Needs the container rebuild.

## 0.245.4 (with 0.245.0 - 0.245.3)
- **New: Maintenance > Convert.** Library files that no browser plays directly are turned into H.264 + AAC in an MP4 of the same picture size, by an **encode worker** (never the NAS). *Re-encode* is for an old video codec (MPEG-4 in AVI, WMV, FLV1 / VP6, MPEG-1 ...): x264 with a quality target and a ceiling of the original's own bit rate, so a file does not grow; AAC / MP3 sound is copied, other sound becomes AAC at the original's bit rate (48 - 128 kbit/s). *Repack* is for good H.264 in an old container (FLV ...): only the container changes, lossless, in seconds. HEVC, VR files and files whose only problem is AC3 sound are not part of it. "Find candidates" reads Stash (files the upgrade search can work on, those with a provider id, are left out); you select several at once, press Convert, and the worker does them one after the other, with progress per row and Cancel. The Stash scene stays: the converted file joins it (scene merge), becomes its primary file, and only then does the old file go to the recycle bin; a run cut off by a restart continues, a failure leaves the original untouched. The new file keeps the name with the ending .mp4. Real example: a 114-minute AVI went from 1.5 GB to 0.9 GB in 4.5 minutes. The queue lives in the database.
- **New settings** (Settings > Quality, "Where to encode"): *Library on the worker* and *Downloads on the worker*, the folders as the worker machine mounts them. They are sent with every job, so the worker needs no `--map` option any more. The worker has to be restarted after the update.

## 0.244.0
- **The library tools use the stash-boxes you added yourself.** Import folder, Unidentified scenes, Compare scenes (identify, search, use), Organize library (the fingerprint check before a rename or move) and the "Organized" hook used to know StashDB and ThePornDB only. They now ask StashDB (when set up), then your own stash-boxes (one batch request per 40 files, only for files the earlier ones do not know), then ThePornDB (exact hashes). A match keeps its provider: "Assign" / "Use this" puts the id on that stash-box's endpoint, the confirmation names it, and the link opens its scene page. A scene that carries only an id of your stash-box is recognised and checked against it. Needs the container rebuild.

## 0.243.21 (with 0.243.19 - 0.243.20)
- **Performers without scenes: several at once.** Every card has a checkbox; "select this page" sits in the toolbar and "Select all N matching" in the bulk bar (the search text and the "hide the ones on the watchlist" switch count). The bar offers "Remove from watchlist (n)" (only the selected ones that are on it; they stay in Stash), "Delete (n)" (red, asks first, cannot be undone) and "Clear selection". The actions run one performer after the other with a counter; one that cannot be deleted stays selected and is counted.
- **The page stays where it is** after you remove or change ONE entry of a long list (it used to jump back to page 1): Performers without scenes, Unidentified scenes, duration findings, Compare groups and Movies & groups > Already in the library. Filter and sort changes still start at page 1.
- **Fix:** the helper that builds the page elements wrote `disabled: false` / `checked: false` as the text "false", which the browser counts as set. The button "Start fingerprint check" (0.243.0) was disabled because of it, and two checkboxes started checked ("hide the ones on the watchlist", and the groups of the Export dialog that are off by default). Fixed for every element.

## 0.243.18 (with 0.242.1 - 0.243.17)
- **Fingerprint tools use the provider you have set up.** Maintenance > Fingerprint check asks StashDB, ThePornDB or a stash-box you added, whichever is set up; with several there is a "Check against" drop-down (the last one used is the default). A run remembers its provider, so a finding's re-check, correction and "File is correct" use the same one. ThePornDB has no batch lookup and is asked one file at a time, with exact hashes only (OSHASH / MD5, never its similarity-based PHASH); the page says that a check of the whole library takes long and you can pick directories instead. Without a StashDB key, Unidentified scenes, Import folder and Organize library (including "Check first") work with ThePornDB alone. Stash-boxes you added are used by the Fingerprint check only for now.
- **Setup guide:** a new optional step "Browser userscript" explains what the userscript does and how to install it (userscript manager, the sidecar's script address with a copy button). "Copy" works over plain http as well.
- **Icons instead of long text buttons** (words stay as tooltips): Reload for the plain "Refresh" buttons, a list icon for "Scenes..." and "Details...", magnifier + list for "Check StashDB scenes", a chain link for "Link movie...", a clipboard with a tick for "Check", counter-clockwise arrows for "Restore" and (with a magnifier) "Last search", the magnifier for "Search now" on scenes as well, and on Activity > Import failed "Search again", "Retry the encode" and "Group anyway". Destructive buttons and the Settings forms keep their words; the delete buttons of a failed movie import are "Delete + search" and "Delete + dismiss".
- **Look:** drop-down fields show an arrow again, every button reacts to the mouse (hover and keyboard focus), the filter bars follow the Stash theme, the movie rows' search buttons are one joined group in the buttons' column like the scene rows', and the number badges in the Maintenance menu are centered in their pill. Destructive buttons are red again (the rule for them never took effect). Taken over from the fork of AnonTester: pictures from Stash are loaded by path from the address the page was opened with (Stash hands out its picture links with its internal host, which the browser blocks as a "Local Network Access" request), and the centered menu badges.
- **Fixes:** "Delete + search" / "Delete + dismiss" on a failed movie import ended with HTTP 500 after the files were in the recycle bin (a variable was never set; the movie stayed in Import failed, pressing the button again finishes it); the opened list of files under a movie row on Import failed no longer breaks the layout; the cover of a movie without a Stash Group says "No group in Stash yet" instead of doing nothing; the space in front of "Dismiss" is only in front of the first of the two Dismiss buttons.
- INSTALL.md: a troubleshooting row for stuttering playback (the browser cannot decode the file, e.g. H.264 in a Chromium without proprietary codecs, so Stash transcodes live on the server; use *Direct stream* to test).

## 0.242.0 (with 0.238.1 - 0.241.10)
- **One look for all of Maintenance.** Sections are tabs with their numbers, the details of a list entry open in a wide dialog, rows share one layout, long harmless buttons are icon buttons (the words are the tooltip), changing actions keep their words and a question, and fields, dropdown lists and the video bar follow the Stash theme. The side menu shows a number behind every page that has something waiting for a decision.
- **Results are kept.** What a check found (the Organize plans, the unidentified scenes, the movie and group lists, provider look-ups per scene, the last Search) is kept in the sidecar or in the browser until a change takes an entry out of it, so opening a page again does not repeat the work; the button "Reload" (circular arrow) asks again.
- **Organize library works like Whisparr's Stash hook:** rename and move return at once (the files are moved, Whisparr and the sidecar's tables follow, ONE Stash scan is started and not waited for, a check in the background reports a miss in History). "Recount" checks every studio against StashDB in the background and keeps the plans; "Details..." shows them; the target folder is the studio StashDB gives the scene itself (a scene of a child studio goes to that folder). Rows that wait for a fingerprint check can be checked, sent to Identify Scene or renamed anyway.
- **Duration mismatch moved into Upgrade wanted** (reason "wrong length": pill "file shorter / file longer", threshold, direction filter, "Run duration check"); candidates wait in "To check" until you release them. Scenes of movie groups and files in movie folders have their own page (Movies > Duration: movie scenes).
- **VR page = the place where the check's doubts are settled:** only unclear files and files the check judged flat although the scene is tagged VR; you say 2D, VR mono or Stereo (3D); a confirmed 2D / mono file goes to Upgrade wanted.
- **Fingerprint check:** rows that StashDB has no fingerprint for get "File is correct" and "Correct + submit to StashDB" (the latter only while Settings allows submitting).
- **Movies & groups:** "Compare groups" is a tab (it replaces "Groups without files"): every empty group, matched with a video, as a duplicate of a group that has files (delete the empty one or dismiss), or without a suggestion.
- **Search and userscript:** the cards show the watchlist state and offer add / remove (the eye and the crossed-out eye with the watchlist, the heart with Stash favorites; only the kind chosen in Settings); watching a studio whose name exists in Stash links it instead of failing; a newly watched entry shows on the Watchlist page at once. The userscript's marks no longer cover StashDB's own dropdown lists.
- Other: "Performers without scenes" as cards (remove from watchlist, delete), "Send to Identify Scene" from Upgrade wanted rows without an id, icon buttons for Now / Last / Manual, the review of a scene in a dialog, a player bar that follows the theme.

## 0.238.0
- Maintenance: the page "Library check" is now **Fingerprint check** (it compares your files' fingerprints with the ones StashDB has registered and finds scenes whose StashDB ID is wrong); the address is unchanged. Its "Needs manual review" rows have a **Re-check fingerprints** button: it asks StashDB again what the file is (fingerprints may have been registered since the check ran) -- a match closes the finding, one other scene turns it into a correction, several scenes make it "ambiguous".

## 0.237.0 - 0.237.8
- **Maintenance > Upgrade wanted reworked.** Rows with a checkbox, screenshot, reason badge, title, chips (resolution, size, bitrate, length, studio, date, own quality profile), state and path. Filters: reason, state (Open / To check / Downloading / On the wishlist / Dismissed / Done / All, each with its number), scenes without an id; a reversible sort (title, size, resolution, bitrate, last searched, scene date, reason). Bulk actions on the selected rows ("Select all N matching"): Dismiss and **To wishlist** (both with Undo), Restore, Search now (at most 10 at a time), Queue for search, and a **quality profile per candidate** (empty = the profile of the Settings; it counts for non-VR files, VR upgrades follow the VR rules). Per row: Search now, Manual (in a modal), To wishlist, Dismiss in Stash's own style. The Dry run button is hidden; Settings > Jobs > Upgrade search > "Dry-run button on Upgrade wanted" shows it again (its result opens in a modal).
- **To wishlist** makes the candidate a normal wishlist release (marked with the file it replaces); the regular wishlist search handles it and the old file goes to the recycle bin after a verified import. Releases > On Wishlist and Activity > Stuck have a filter "With upgrades / Hide upgrades / Only upgrades".
- **Upgrades never take a worse file:** a scene that is being upgraded (the upgrade search, "To wishlist", a re-add) is held by EVERY search -- the wishlist's own, RSS and targeted ones included -- to taking only a release above the file in the library; a name without a resolution is not accepted and the last-resort kinds of the normal wishlist (2160p scaled down, SD after the configured days) do not apply.
- **Check the whole library** (button on Upgrade wanted, started by you, opt-in): looks at every scene of the library once. It runs the duration check over the whole library (the providers' lengths are kept for 30 days, so a second run is quick) and adds files that are clearly shorter or longer (5 %) as candidates; then it looks for 2D / mono VR files, VR files below a bitrate (Settings > Jobs > Upgrade search: default 8 Mbit/s; before: a width / bitrate rule) and files below the cutoff resolution of the quality profile (scenes in Groups -- films -- are left out). It runs in the background with progress; the result of the last run is kept and shown on the next visit.
- Wrong-length candidates found by the library check wait in the state **"To check"** and are not searched automatically (a length that disagrees with the provider's is as often the provider's mistake as the file's); "Queue for search" releases them, "To wishlist" / Search now / Manual / Dismiss decide at once.
- The candidate refresh no longer fails on a scene that is gone from Stash.
- New sidecar parts: POST /maintenance/upgrades/bulk, /library-check/start and /status, column upgrade_candidate.quality_profile_id, settings upgrade_dry_run_button and vr_upgrade_min_mbps.

## 0.236.0 - 0.236.9
- **Scan:** a provider feed that fails (a request timing out on a deep page; read timeout 15 s) now falls back to the per-entry scan like a feed that cannot reach back to its watermark -- before, the whole provider was skipped. A clean fallback also moves the feed watermark forward (to 30 minutes before now), so the next feed read is short again; before, the fallback never advanced it and the feed fell further behind with every run.
- **Search modal:** "Last" and "Manual" open in a modal (Stash's own dialog markup, so a theme restyles it) instead of pushing a panel under the row. Sort is a button group (Best match / Indexer order, Age, Size, Quality, Seeders, Name; a second click reverses), the search field and the VR choice sit in the same row, each result is a row with chips (indexer, quality, size, age) and the Grab button on the right, and the scene (title, performers, studio, date) is shown under the heading. "Now" keeps its status text, now under the buttons so they do not move.
- **Release age:** the possible match on On Wishlist shows how old the release is ("34 days old", "412 days old (about 14 months)") and warns "older than the scene" when it was posted more than 30 days before the scene's own date (also in Manual and Last).
- **Confirmations never shift anything:** every question ("...? Yes / Cancel") is an overlay over the button that was clicked (as in a calendar pill); the result text of a row's buttons has its own line.
- **Undo** for "Not this one" (On Wishlist) and "Reject" (Needs review) of a possible match: the candidate comes back for review (kept in the sidecar's memory for the Undo; gone after a restart).
- **Icon buttons** (a shared helper, the words are the tooltip) on Activity > Import failed (play, fingerprint, check, upload) and for "Search now" / "Open group" on movie rows; Dismiss buttons use Stash's own danger styles. A spinner shows in front of every running search status. Activity > Import failed: **Re-check fingerprints** asks the provider again; an exact match imports the file, otherwise it says how many fingerprints the provider has and how close the nearest perceptual hash is (only an exact match imports automatically).

## 0.235.8
- Dismiss buttons use Stash's own button classes and follow its theme: "Dismiss" is the outlined red, "Dismiss & Delete" the filled red of Stash's Delete button.
- Movie rows (Activity > Stuck, Movies page): "Search now" and "Open group" are icon buttons (words as tooltip); "Search now" shows a spinner while it runs.

## 0.235.2 - 0.235.7
- Activity > Import failed: **Re-check fingerprints** asks the provider for the scene's fingerprints again (someone may have submitted some since the download was judged). An exact match imports the file like a verified one; otherwise nothing changes and the row says how many fingerprints the provider has and how close the nearest perceptual hash is. Only an exact match imports automatically (the 8-bit tolerance is for files this sidecar re-encoded itself); a file within 8 bits is very likely the same video in another encode, and "File is correct" is the way to keep it.
- The buttons of that row are icon buttons (play, fingerprint, check, upload; the words are the tooltip), "Fix wrong download" keeps its text. The "Correct + submit to StashDB" button is hidden while submitting fingerprints is switched off in Settings.
- Release rows: the result / progress text of a row's buttons has its own line under the row's text (it used to widen the buttons' column and shift the list), and the confirmation question of a button is an overlay over the buttons' place, as in a calendar pill, so nothing moves. Needs review keeps its own layout.

## 0.234.5
- A running search shows a small spinner in front of its status text everywhere (Now, Last, Manual, the Search page, Maintenance searches, film searches, the indexer test, the torrent actions on Activity).

## 0.233.0 - 0.234.4
- Browser userscript for stash-box sites (Tampermonkey or Violentmonkey), served by the sidecar at `/userscript/srm.user.js` (see INSTALL.md). On StashDB scene pages and scene cards: **Send to wishlist** (searched by the schedule), **Send and search now**, **Open in Stash** (for every scene in your whole Stash library, not only the wishlist), **Copy Stash-ID**, and a status colour (the colours of the Release Calendar: green imported / in the library, purple on the wishlist, blue found by a scan, red import failed, grey dismissed). A scene page shows two chips, "Stash" and "SRM"; on a card only a status dot shows until the pointer is on it; dots pulse while the status loads.
- On performer and studio pages: the same chips and an eye button to **Watch** (created in Stash first when missing; Favorite flag or watchlist tag, as set in the plugin) or, crossed out, to take it off the watchlist again (only the mark is removed, nothing is deleted in Stash), plus Open in Stash.
- New endpoints: GET /userscript/state, POST /userscript/wishlist, GET /userscript/entity-state, POST /userscript/watch.

## 0.232.1 - 0.232.3
- Activity > Downloading & importing: a download that waits for its re-encode says "Waiting for the re-encode" and who is expected to do it. With the encode worker offline the text is amber and tells you to start it (or use "Encode on the NAS now"); every variant shows how long the job has waited.
- History: a scan that had failed entries lists them in the entry's details (provider, kind, name, error; up to 25).
- Encode worker: a sidecar restart no longer throws away a running encode. The worker keeps encoding when a progress report does not get through, the sidecar tells a worker that keeps reporting "still yours" during the first ten minutes after a start and hands the queued job back to the worker that is encoding it, and the final report is retried every 30 s for 15 minutes. A worker that is already running keeps the old behaviour until it is restarted (do that between two encodes).

## 0.232.0
- Maintenance > Duration mismatch has the layout of Upgrade wanted (colored badge, screenshot, title linking to the scene, lengths, buttons in one group).
- Maintenance > Upgrade wanted can be filtered by why a file is on the list: 2D file -> real VR, mono VR -> stereo VR, VR below 4K, quality below cutoff (all, or by the current file's resolution), re-added, wrong length, done; every choice shows its count. Scenes without a provider id are hidden by default (a checkbox shows them).

## 0.230.1 - 0.231.7
- **Torrents are watched** (Settings > Search & Quality > Torrents; see INSTALL.md). Every 30 minutes the running torrents of scenes and movies are checked. A torrent without progress for an hour (almost nothing downloaded) is replaced by another torrent when the search finds one: the dead one is removed from qBittorrent with its partial data and never used again (blocked by its hash, not its name). Without another torrent it is shown as stuck and searched for again every 6 hours. A torrent with real progress that stalls, one in an error state or one gone from the client is only flagged. Activity > Stuck lists them with seeds, peers and availability and the buttons Find another, Alternatives, Re-add, Keep waiting and Remove. Only observed time counts: while the sidecar or the download client was not running nothing is concluded from the silence. A search that could not be made (indexer not answering) is no longer taken for "no other torrent exists"; with the indexers down the best torrent of the last search is added from its magnet link.
- Torrent choice: seeders count. The best resolution wins when it has plenty of seeders (default 10), otherwise a lower resolution with at least three times as many; inside a resolution the most seeders win. A release name without a resolution is judged from the scene's length and the size; the search log and the manual search show seeders, peers, the estimated resolution and a "size?" note. The duplicate guard and the torrent blocklist use the info hash.
- The search log ("Last") shows seeders and peers and has a Grab button on every result; it keeps up to 500 results per search and is only loaded when "Last" is opened. Release names that are really a post text are cleaned for display.
- A download link that answers with a redirect to a magnet link is added to qBittorrent as that magnet link (before: "InvalidSchema").
- The status of a torrent on Activity, Releases > On Wishlist and Stuck shows the download client's numbers of this moment (seeds, peers, availability, stall time). The Activity number is there from the first moment; the "live updates unavailable" notice no longer flashes when a tab is clicked.
- Phone screens: the buttons of Releases > On Wishlist and the Activity tabs wrap under the text. The browser tab of the plugin's pages is titled "SRM Plugin | <Stash title>". Settings > Connections: Firefox no longer offers to save API keys as logins. History: "Added to the wishlist" is written before the search's own entries.

## 0.230.0
- Indexer search: a scene whose StashDB studio is a performer-named creator but whose release carries the SITE's name ("Site.Performer.Title.Words...") is found now. (1) The scene's "Studio" link names the site (`https://www.example-site.com/watch/...` -> `examplesite`): the queries "<site> <first performer>" and "<site> YY.MM.DD" are added after the existing ones, except when the site is the studio's own name or part of it. The links are fetched from StashDB once per scene at its first search and stored; ThePornDB scenes are not asked. (2) A title that ends in " - <cast>" is also searched without that tail, right after the full title: no release name carries it and the indexers want every word. The queries stay staged: the search stops at the first plausible lead.

## 0.228.5
- Import folder: a scene that was sent to Review: Identify Scene shows "in Review: Identify Scene" instead of the "Send to Identify Scene" button, also after a reload or a new analysis.

## 0.228.4
- Import folder: "Refresh" also checks the analysis on screen and makes it again when the folder changed since (a file that was moved meanwhile no longer stays in the list).

## 0.228.3
- Maintenance > Unidentified scenes: "Park in _UNMATCHED" on every row moves the file of a scene no provider knows to `scenes/_UNMATCHED/<its folders>`, like Review: Identify Scene's "Move to _UNMATCHED". The Stash scene and its data stay; a backup is made.

## 0.228.0 - 0.228.2
- Import folder > Needs a look: "Import anyway (I checked it)" for a scene that has a provider id but whose file the provider cannot confirm by fingerprint (no fingerprints stored there, they differ, no local phash yet, the lookup failed, or a near match of a file older than the release date). After you looked at the file it is placed like a verified one; History records that you confirmed it. A provider scene another scene already holds, several files and a taken name are not overruled.
- Before the provider's data is written over a scene (every import, "Import anyway" included) the scene's metadata -- title, date, studio, performers, tags, ids, links, groups -- is saved as a JSON file in the backups folder; History names it. The confirm of "Import anyway" shows the scene's title next to what the provider says and states that the provider's data replaces the scene's.

## 0.227.2
- Import folder > "Complete via ThePornDB...": "Preview" opens the movie's ThePornDB page (it opened the shop page ThePornDB lists as the source).

## 0.227.1
- Import folder: the analysis kept from the last visit is only shown while nothing has changed. Every analysis carries a signature of what it depends on (files, provider ids, Groups and their links, Organized); when the current one differs (a Group was made, a link added, a scene marked Organized ...) the analysis is made again by itself.

## 0.227.0
- NEW Import folder > "Complete via ThePornDB...": for a file whose Group exists (e.g. scraped from a shop page) but has no ThePornDB movie link yet. It searches the movie at ThePornDB (one request; each hit shows year, studio and length next to the file's length, "length matches" within 10 %); "Link this movie" adds the ThePornDB page to the Group's links -- the import takes a Group with that link for a confirmed film -- and fills the Group's EMPTY fields (date, length, director, synopsis, a local studio). Nothing that is set is changed, the name and the covers stay. `POST /maintenance/movies/tpdb-search`, `POST /maintenance/movies/link-tpdb`.

## 0.226.1 - 0.226.3
- Import folder: the analysis result is shown as tabs (Ready / Movies / Identified / Needs a look / Unknown, each with its count) like the other pages. The source list loads itself ("Refresh" instead of "Load sources") and the last analysis is kept in the browser. Files no fingerprint knows get the hand tools of the other pages: "Play in Stash", "Make a movie..." (create the film's Group from a title or scrape it from a page, the same panel as Maintenance > Movies & groups) and "Send to Identify Scene".

## 0.226.0
- Import folder: the source folders are yours to choose. "Add folder" opens Stash's own folder browser; "Check this folder" is a dry run (video count, problems: the library itself, a folder that holds it, an unreadable or empty folder); "Add as import source" puts the folder on the list and, when no Stash library covers it, adds it to Stash's libraries (the old list is saved first) and starts a scan with phashes -- so folders Stash never saw can be imported too. "Remove from list" only takes a folder off the list; "Finish source" removes the finished folder from it as well. The fixed default folders are gone: a new installation starts with none. `POST /maintenance/import/add` (confirm), `GET /import/add-check`, `POST /import/remove`.
- Import folder, duplicates: a file whose provider scene another local scene already holds shows both sizes in the review text ("1920x1080 8.2 Mbit/s here, 1280x720 3.1 Mbit/s held: this one looks better"). A hint only; nothing is moved or deleted by it.

## 0.225.5
- Releases page (list view and calendar) and the Movies lists: Type (All types / Studios / Performer) and VR (VR + Non-VR / VR / Non-VR) are drop-downs now, like the other lists' filter bars. Presets keep working. (Plugin only.)

## 0.225.1 - 0.225.4
- Filter bar of the paged lists (Activity, History, Maintenance ...) stays on ONE row: the button groups became drop-downs ("All releases / Movies / Scenes" -- new, on lists that hold scenes and movies --, "All types / Studios / Performer", "VR + Non-VR / VR / Non-VR", "All additions / Added late / Not added late"). The drop-downs are readable on the dark bar and wide enough for their labels. (Plugin only.)

## 0.225.0
- Activity's Stuck / Downloading / Imported lists get an All | Movies | Scenes switch. (The "Filter (n)" menu that came with it was replaced in 0.225.1.)

## 0.224.0
- Activity > Stuck has two buttons because scenes and movies share the list: "Search all stuck scenes (N)" (one targeted indexer query per stuck scene release) and the new "Search all stuck movies (M)": the movie search (1-4 queries each) for every stuck movie, once, in the background. The confirm names the most queries it can send, a plausible release becomes a candidate in Needs review, nothing is downloaded, the result line lands in History. `GET /films/stuck` (preview), `POST /films/search-stuck`. A scene-only or movie-only Stuck list shows only its own button.

## 0.223.0
- NEW SABnzbd Archive purge: SABnzbd 4.2+ keeps a deleted history entry in its Archive and its duplicate detection reads it ("Duplicate NZB" for a release downloaded long ago). Once a day the sidecar removes the Archive entries older than `sab_archive_purge_days` (default 30, 0 = never; Settings > Schedule > "SABnzbd archive") from every enabled SABnzbd client -- only its category when the client has one, never a newer entry. After a run the archive is read again; if SABnzbd ignored the call a warning says so. `POST /download-clients/{id}/purge-archive` (dry run by default, `older_than_days`) does it by hand.
- Movie search: an apostrophe in the title no longer hides the release. "Joe's Movie 13" is written Joe.s.Movie.13 or Joes.Movie.13 in release names; a lone s / t / d / m / ll / re / ve now belongs to the word before it, and the plain spelling is asked as the last query for titles with an apostrophe.

## 0.222.2
- Movie search: a release of ONE SCENE is no longer offered as the movie. A scene release was only known by a four-digit date (2011.06.28); now a yy.mm.dd date (11.06.28) and a scene mark in the name ("Sc4", "Scene 2") count too.

## 0.222.1
- Movies > On Wishlist (Stuck): the manual search has "Grab as one scene" next to Grab. When the search finds only ONE scene of the movie, the file joins the movie's Group and the movie stays wanted for the other parts (like "Accept as one scene" in Needs review).
- The manual search of a movie marks the releases the movie rejected before ("tried before"), like the scene search; only the release's own name, not its other resolutions.

## 0.222.0
- NEW Upgrade search for movies. A movie on Movies > Upgrade (its file is below the quality profile) is searched for a BETTER release with the same movie search (same pace and per-run count as the wishlist; "Search now" on the row does it at once, and the manual search + Grab work on the row too). The release name must say a resolution that is at least the profile's smallest one and higher than the owned file's; a name without a resolution is not taken. A candidate waits in Activity > Needs review ("Upgrade · Movie"; Accept = download, Reject = never this release for this movie) -- nothing is downloaded by itself. Only a Group with exactly ONE scene and ONE file is searched.
- The import of an upgrade checks the length like any movie import, then merges the new file's scene INTO the owned scene (Stash sceneMerge, like a scene upgrade: metadata, rating, play history and the place in the Group stay), makes the new file primary and puts the old file in the recycle bin. If the owned Group is gone or the download has several files, both files stay and the movie is Import failed. Every failure (download failed or lost, unreadable file, "Wrong movie") sends the movie back to the Upgrade list, never to the wishlist, with the release blocklisted.

## 0.221.12
- Movies: a wishlist movie whose Stash Group has a file now that covers the movie (length within +-15 % of the ThePornDB length) leaves the wishlist and counts as imported with that Group. This runs before every automatic movie search; `POST /films/adopt-filled` (dry run by default) does it by hand. A file below the quality profile's smallest resolution puts the movie on the new Movies > Upgrade tab instead; "Keep this file" takes it off that list. A movie without a known length, or with parts added by hand, is left alone.

## 0.221.11
- NEW KDE Plasma 6 widget "SRM Encode Worker" (`worker/plasmoid`): shows what the encode worker does (state, file, progress bar, speed, time left, method, last result) and has Start / Stop / Restart buttons. The worker writes its state to `$XDG_RUNTIME_DIR/srm-encode-worker/status.json` (`--status-file`) and ends cleanly on SIGTERM / Ctrl+C (ffmpeg stopped, half file removed). `worker/install.sh` sets up the systemd user service (not enabled at login) and the widget.

## 0.221.10
- Manual search: the "tried before" mark is true again. It marks only the release's OWN name (before, a failed 2160p also marked the SD and the 1080p of the same release) and says why: "declined before" (declined in Needs review) or "tried before" (download failed or blocklisted). The badge sits next to the Grab button.

## 0.221.9
- The cleanup of SABnzbd's history removes entries for real (`archive=0`). SABnzbd 4.2+ only moves a deleted entry to its Archive, and its duplicate detection still reads the archive: a release this program had imported or rejected failed with "Duplicate NZB" when it was picked again. Entries archived before stay there until they are deleted from the Archive in SABnzbd (History > Show Archive).

## 0.221.8
- A download the client no longer knows (not in its queue, not in its history) and that was grabbed more than 30 minutes ago no longer waits for ever on "Download complete -- waiting for import": the job is dropped and the scene (or movie) goes to Stuck with "download lost". The release is not blocklisted.

## 0.221.7
- The cleanup of SABnzbd's history no longer removes the entry of a download whose import is still open.

## 0.221.6
- Activity > Import failed: "Retry the encode" for a release whose re-encode failed (the download is still in place). "Search again" would have left the downloaded file behind.

## 0.221.5
- Encode worker: the sidecar's check of a worker's result (decoding the whole file) runs in the background; the worker's "done" request used to wait for it and timed out on a NAS. The job is held ("checking the result") and cannot be handed to another worker meanwhile.

## 0.221.4
- A re-encode is checked by decoding the whole new file before it counts as done. A hardware encoder can report success and still write a broken stream (found with a VAAPI encode: CABAC errors). A damaged result is thrown away, the encode is repeated on the CPU, and a hardware encoder that wrote a damaged file is switched off until the next restart.

## 0.221.3
- A download the client reports as failed (e.g. SABnzbd "Duplicate NZB") no longer leaves the scene on Stuck with the status "grabbed": it says "download failed: <reason>".
- Manual search: a release this scene has been through already (rejected, blocklisted, failed download) carries a "tried before" mark, and Grab asks again before fetching it.

## 0.221.2
- Movies: a wishlist movie whose Stash Group was deleted is taken care of automatically before each movie search. A movie that came from an empty group is dismissed (Restore brings it back), any other movie just forgets the dead Group, so its cover no longer leads to "No group found". `POST /films/forget-dead-groups` does the same by hand (dry run by default).

## 0.221.1
- Movies: a movie whose remembered Stash Group was deleted in the meantime no longer fails at the import; a new Group is made from the movie's data.

## 0.221.0
- Movies, Activity > Needs review: "Accept as one scene" next to Accept. The found file is only one scene (part) of the movie: it skips the length check, joins the movie's Group (the next parts join the same one) and the movie stays on the wishlist, with the accepted release rejected for it so the search proposes the other parts. "All parts are in" on the Movies page takes the movie off the wishlist.

## 0.220.0
- Encode worker: Settings > Quality > "Where to encode" can hand the re-encode of a 2160p download to another machine (`worker/srm_encode_worker.py`, plain Python 3 plus ffmpeg; it only pulls jobs, a job waits while the machine is off). "Encode on the NAS now" on the waiting row and "Encode here if no worker takes it within (hours)" keep the queue from stalling. INSTALL.md has a section for it.

## 0.219.2
- A re-encoded scene is verified by its phash with a tolerance of 8 bits (its file hashes necessarily differ). A far-off phash gives the normal "different video" failure; a provider without fingerprints still imports it.

## 0.219.1
- After a re-encoded scene is imported, the 2160p original is removed from the download folder.

## 0.219.0
- The re-encode is its own stage: the import run only queues it and goes on with the other downloads. One background thread encodes one file at a time and then starts an import run that picks up the result.

## 0.218.7
- Re-encode settings: format H.265 (default) or H.264 (larger files, the only hardware encoder some chips have) and CPU speed medium / fast (default) / very fast. HDR sources stay 10-bit H.265 on the CPU. The hardware self-test runs per format.

## 0.218.6
- The hardware self-test also tries `-low_power 1` (the only HEVC encoder on some Intel generations); the working variant is used for the real encode and the reason for a failed test names both attempts.

## 0.218.5
- The image installs the non-free Intel media driver (needed to encode HEVC on recent Intel chips), vainfo and the Mesa VAAPI drivers for AMD (untested). INSTALL.md lists what is supported (Intel, AMD; NVIDIA not yet). The progress line and history name the method ("hardware" or "CPU: why not").

## 0.218.4
- Activity > Needs review: a 2160p last-resort candidate says "will be re-encoded to 1080p on accept".

## 0.218.3
- Search, more tolerant about the date: studios often date a release a day off from the provider. When the exact date finds nothing, the queries also try the day before and after (2 more requests for a scene that is not found). A release of the scene's own studio, one day off, whose name holds nothing the title / performers do not explain, is offered under Needs review (never grabbed automatically). For an older scene the review may offer a 2160p / SD release.
- The review rule "names every credited performer" uses the performers' own names again (an alias can be another person's stage name).

## 0.218.2
- Search: a release that names the performer by the credit the scene gives them ("as Kitty Wild" for the performer "Xenia Blondi") or by a full-name alias is recognised now (together with the right date). Short single-word aliases are not used.

## 0.218.1
- A release that was rejected or blocklisted for one scene no longer stays refused for every other scene: the duplicate guard refuses a name that is in the client's history or in the program's own list of downloaded releases only when that release was imported (it is in the library). The list of removed history entries records how each entry ended (imported / rejected).

## 0.218.0
- Last resort for older scenes: when nothing in the quality profile exists for a scene that is at least 10 days old (setting, 0 = off), a 2160p release is taken and scaled down to 1080p HEVC before the import (ffmpeg, quality target = variable bitrate, default 24; hardware encoding through /dev/dri when it works, else the CPU; progress on Activity). An SD release is taken as it is (switch). A failed encode imports nothing and leaves the download in place. A re-encoded file has new fingerprints, so it is finalized without the fingerprint comparison. Not for VR and not for upgrades. Settings > Quality > "Last resort for older scenes"; the Docker image includes the Intel VAAPI driver (INSTALL.md: add /dev/dri to the compose file).

## 0.217.1
- Search: two gaps found by running the wishlist through Whisparr's own search as a dry run: (1) the search stopped widening its queries at the first plausible-looking result even when that one was blocklisted or taken for another scene -- it now only stops at a result that could really be taken; (2) a studio called "Some Studio: The Series" is released as "FamilyStrokes.26.10.16...", so the studio+date query is also tried with the name before the ":" (or " - ") subtitle.
- The "Whisparr" search button is gone under the default "bookkeeping only" setting: Whisparr's indexers have search switched off there, so the button found nothing. It stays for the settings in which Whisparr searches.

## 0.217.0
- Default view for the Releases page: next to the filter presets dropdown a star button makes the selected preset the default -- the page (List and Calendar) then opens with that filter already applied (e.g. Non-VR + StashDB only). Click the star again to remove it.

## 0.216.1
- Bulk dismiss buttons count scenes, not release rows ("Dismiss 10 on this page" next to "Dismiss all 9 matching" was a scene with two rows).

## 0.216.0
- Dismiss streak per studio: after 10 dismisses of one (sub-)studio in a row without putting one of that studio on the wishlist in between, the Dismiss card offers to hide the studio instead. Without a yes the next offer comes after 10 more dismisses. Single dismisses of new/backlog releases that came in through a studio count; "Dismiss N shown", wishlist dismisses and performer hits do not. A wishlist add or import of the studio starts the count again; Undo takes one back.

## 0.215.2
- Calendar view: "Hide studio" (eye icon next to the dismiss cross on a pill) for a release that came in through a watched studio. Asks first, has Undo; same action as the button in the List view.

## 0.215.1
- Cleaning the client's history also removes the entries of downloads this program rejected itself (blocklisted release names, quality-rejected downloads, other encodes of a blocked release) and of imported movies whose stored title ends in the NZB's first file name (".par2"). An entry marked as someone else's download by the post-processing script is never removed.

## 0.215.0
- Like Sonarr / Radarr / Whisparr ("Remove Completed"): once a download is imported for good, its entry is removed from SABnzbd's history -- only entries this program downloaded, never other programs' downloads, files untouched. Runs after every file-import check; per client switch "Remove completed downloads from the history" (default on) in Settings > Download Clients; "Clean history" per SABnzbd client does the same for everything already there (counts first, asks before).
- The release name of every removed entry is kept in the program's own records (part of the export), and the duplicate guard and the "Wrong download" blocklist read it, so a release is never fetched twice because the history was cleaned.

## 0.214.3
- The search button group (Now, Whisparr, Last, Manual) starts with a magnifier, so it is clear that all four buttons are searches.

## 0.214.2
- The movie button "Dismiss & delete group" is called "Dismiss & Delete" and has the same muted red as Dismiss.

## 0.214.1
- Activity > Stuck: movie rows (wanted, nothing found) have Dismiss, and "Dismiss & Delete" when the movie came from an empty Stash group -- the same buttons as on the Movies page, now one shared function.

## 0.214.0
- Stuck / On Wishlist rows: the search buttons are one joined group -- Now (new: the automatic search for this one release, right away, whatever the back-off says), Whisparr, Last, Manual -- and Dismiss sits apart from it. The same button names appear wherever the manual search is offered.

## 0.213.11
- The plain Dismiss buttons are a muted red, so they are not mistaken for the neighbouring buttons (calm on the dark theme too).

## 0.213.10
- The header health light compares the sidecar version with the plugin version: on a mismatch the dot turns amber and the tooltip says to rebuild the sidecar or update the plugin.

## 0.213.9
- The green health light in the page header shows the sidecar version ("Sidecar v0.213.9").

## 0.213.8
- Wishlist rows that came in through a studio now show the studio with its icon and the performers beside it without an icon, each linked to Stash (mirror of a performer row: performer with icon, studio beside it).

## 0.213.7
- Activity > Stuck and Releases > On Wishlist: the performers of a scene are shown next to the studio ("with A, B, ... +N"); read once per scene from the provider and stored.

## 0.213.6
- Search: a release is also accepted when its name carries the scene's exact date and at least two of the title's significant words and names nothing foreign to the scene (studio compilations, whose releases name none of the performers).

## 0.213.5
- Activity > Stuck and Releases > On Wishlist: a "Dismiss" button on wishlist releases nothing was grabbed for, with Undo; a release that is monitored in Whisparr is unmonitored there too.

## 0.213.4
- RSS search mode: a wishlist scene dated further back than the RSS feed reaches (the provider added it days after the release) now gets one targeted indexer search in the next run instead of after a full day (at most 10 per run).

## 0.213.3
- New: "Restart sidecar" in Settings > General > Backup & move and after an import, so no command line is needed. The container ends its process and Docker starts it again (compose `restart: unless-stopped`); the page waits until it answers again.

## 0.213.2
- Moving to another machine: the import is no longer refused because the new installation's watchlist is not empty (the setup guide fills it from Stash by itself and the import replaces it anyway). Only releases and movies still make an installation "not empty". INSTALL.md says to choose "Later" in the setup guide's last step.

## 0.213.1
- Settings > Connections (Prowlarr, Whisparr, StashDB, ThePornDB): URL and API key are in one form with one Save; "Check connection" saves what you typed first. The check says "no address saved yet" when no URL is saved.

## 0.213.0
- New: Maintenance > Movies > Compare groups. Film folders without a group are shown next to the empty groups they may belong to (the same film under a slightly different name: "Vol. 19" / "19", "The Perfectionist" / "Perfectionist, The", "Lesson 20", accents, brackets, roman numerals). The numbers in the names must be the same; the year is only a hint. "Add to that group" puts the video(s) in that group and opens it, "Not this" hides that pair for good (with Undo). A second list shows the empty groups that no folder matches. Nothing changes without a click.

## 0.212.5
- Movies & groups > Scrape…: a page the scraper cannot read right away (some sites refuse a request now and then) is tried up to three times, and a final failure is shown as a readable message instead of "HTTP 500".

## 0.212.4
- Movies & groups > Scrape… > Page address: the confirmation no longer shows the pasted address as the group's name; it says the name and data come from the scraper.

## 0.212.3
- Movies & groups > Videos without a group: when a group of the same name already exists (it can be another film), the row also offers "Create new group" and "Scrape…" next to "Add to that group".

## 0.212.2
- Maintenance > Upgrade wanted: a file whose scene has no StashDB / ThePornDB id no longer shows Dry run / Search now / Search…; the row says to identify the scene first and links to Maintenance > Unidentified scenes.

## 0.212.1
- Movies & groups: the group created by "Create group" opens in a new tab reliably (the tab is opened inside the click, so the browser does not block it).

## 0.212.0
- Maintenance > Movies & groups > Videos without a group: after "Create group" the row stays and shows "Open group", so scrape or identify can be done right away.
- New per row: "Scrape…", built like Stash's Edit Group page. The page is read by whichever group scraper installed in Stash handles its address. Way to a page: a title search at a source (AdultDVDEmpire today; Stash's group scrapers only read a page, so the search is done by the sidecar and more sources can be added) or a pasted page address. "Preview" opens the result's page in a new tab; "Create group" lets Stash's scraper read it and creates the group with its data (name, date, length, director, synopsis, studio and tags that exist in Stash, covers) and puts the scene(s) in it.

## 0.211.6
- Search: a release name that says SD without "480p" (an "SD" segment, or the SD variant of a release group) now counts as 480p, so it no longer lands in Activity > Needs review when the quality profile does not allow SD.

## 0.211.5
- Live updates (and the export upload) also work when Stash is opened over HTTPS behind a reverse proxy: the plugin then opens the socket on the page's own address (wss://<stash host>/events/ws) instead of the blocked ws:// one. INSTALL.md describes the proxy setup for Nginx Proxy Manager (with and without Authelia) and plain nginx. (Contributed in pull request #1.)

## 0.211.4
- Maintenance > Duration mismatch: lengths are shown as [h:]mm:ss, the badge shows the difference with the percentage in brackets, and a provider length under 10 seconds counts as no length. (Pull request #1.)

## 0.211.3
- Requests to Prowlarr wait up to 30 seconds (was 15). (Pull request #1.)

## 0.211.2
- A scene you already dismissed stays dismissed when another watched entry (performer, studio, parent studio) reports it later; before, it could show up in the Calendar again.

## 0.211.1
- Activity: movies that are wanted or failed get the "Search…" button (own search term + Grab), like scenes and the Movies page.

## 0.211.0
- Search page, By tag: tags can be excluded. Click a tag once = scenes must have it, twice = scenes must not have it, three times = off. Presets keep the exclusions.

## 0.210.0
- Search page, By tag: select several tags at once, a scene must carry all of them. The selection stays while you search for more tags.
- Tag combinations can be saved as presets (per provider).

## 0.209.3
- Dismiss (Calendar, List, late additions): a failed request now shows "Dismiss failed" instead of failing silently.

## 0.209.2
- Inline questions ("Add to wishlist? Yes / Cancel"): when the question does not fit on one line the text wraps and the two buttons stay together.

## 0.209.1
- Search page: on a scene marked "In library" the cover and the title open the scene in Stash; the separate button is gone.

## 0.209.0
- Search page: scenes that are already in Stash get "Re-add" and "Re-add + search". The scene goes back on the wishlist; after a verified download the new file replaces the old one (the old file goes to the recycle bin).
- Maintenance > Duration mismatch: lists library scenes whose file length differs from the provider's length by more than a threshold (default 5 %, shorter or longer), with Re-add per scene. Scenes without a provider length are not checked.

## 0.208.1
- Releases list: a release that came in through a watched studio but belongs to one of its sub-studios now shows the scene's own studio next to the watched one, so "Hide studio" is clearly about the sub-studio.

## 0.208.0
- Search page, ThePornDB: a "Movies" tab searches ThePornDB movies and puts one on the film wishlist ("Add to film wishlist"); a movie already there shows "on film wishlist".
- Search page: the tag search is now "By title | By tag" under Scenes and only offered for providers that can do it (StashDB and added stash-boxes, not ThePornDB).

## 0.207.2
- Search page: a scene marked "In library" has an "Open in Stash" button.

## 0.207.1
- Search page: a scene that Stash already has (a file under the same provider id) is marked "In library" and cannot be added again, also when this program never saw it before. If Stash does not answer, the search works as before.

## 0.207.0
- Search page: new way to search scenes by tag (StashDB and added stash-boxes): the term finds tags, a click lists the tag's newest scenes with Add / Add + search. ThePornDB cannot do it (its tag filter returns nothing).
- Search page: the image and title of every card open the item's page on the provider's website.

## 0.206.1
- Search page: the plugin waits up to 60 seconds (was 20) for a search, so a slow stash-box no longer ends in "Read timed out" while the sidecar is fine.

## 0.206.0
- Search page, scenes: a scene this program already knows is shown as such, also on a new search. On the wishlist: purple with "On Wishlist", "Search now" and "Dismiss"; imported: green; import failed: red; dismissed: grey with "Restore". After "Add" / "Add + search" the card changes at once.

## 0.205.6
- Search page: the cards of a page have the same height; scene images are 3:2, performers 2:3, studio logos sit whole in a square box. Missing images are a grey box of the same size, the buttons sit at the bottom of the card, long words wrap.

## 0.205.1
- Fix: "Possible match" on the wishlist no longer offers a release in a resolution the quality profile does not accept (e.g. 2160p while the profile takes 1080p / 720p).

## 0.205.0
- Two ways to put a release on the wishlist: "Add" only adds it (the scheduled search finds it later), "Add + search" also asks the indexers right away. A slow indexer no longer ends in a time-out error: the search runs in the background after 20 seconds, the result is in Activity / History, and a second click does not start another search.

## 0.204.3
- Compare / Review "Search via Stash scraper": ThePornDB is offered as Stash's stash-box (the same source as "Scrape with ..." in Stash) instead of the community scraper of that name, which failed on systems that cannot verify the certificate chain of its server.

## 0.204.2
- Maintenance: the number behind "Review: Identify Scene" (and the other links) follows the list while scenes are worked off.

## 0.204.1
- Review: Identify Scene: opening a single scene showed the word "null" above the buttons at the bottom. Fixed. A timeout of Stash's scraper now says that Stash itself is reachable and suggests pasting the scene's page address instead of a title search.

## 0.204.0
- Setup without copying, contributed by AnonTester: the plugin's only setting is the Sidecar API URL. The Stash API key and the StashDB / ThePornDB keys are read from Stash itself (the keys never pass the browser); the Stash URL is prefilled from the browser's address and confirmed in the setup guide. Other stash-boxes set up in Stash (FansDB, JAVStash ...) are offered as providers and created on request. "Update keys from Stash" overwrites typed keys on purpose.
- The download client form has a "Test connection" button that checks the details as typed (qBittorrent or SABnzbd) before saving; the old check no longer assumes SABnzbd.

## 0.203.1
- Fix: the setup guide's "Finish" step showed the word "null". New FIRST_STEPS.md with screenshots (documentation).

## 0.203.0
- Organized hook: scenes with a provider id in the Whisparr library folder (scenes/) are handled too, planned and moved like Maintenance > Organize library does for one scene.

## 0.202.0
- Maintenance > Organize library checks existing films against the movie templates (folder, file name, year, capitals, edition notes such as "(DVD + Blu-ray Combo)") and offers to fix the differences. The warning about other renamers only appears while the Organized hook is on and another renamer is enabled.

## 0.201.0
- Activity: "Search all stuck now" sends one targeted indexer query for every stuck scene, after asking.

## 0.200.0
- Adding a performer or studio to the watchlist can load its catalog (setting: off / ask / automatic); the catalog works for every stash-box (FansDB, JAVStash ...), not only StashDB. Each stash-box has its own query delay and favorites interval (default: StashDB's); favorites of other boxes are synced too.
- Download clients: "Take over from Prowlarr" prefills name, type and address from Prowlarr's own client.

## 0.199.0
- New metadata providers get different colours. Search page: wrapped scene cards no longer spill text into the neighbouring pill.

## 0.198.0
- The Organized hook has its own section with a switch (off by default) and a mode (preview only / move for real).

## 0.197.0
- Safety check for moving and renaming (Settings > Import & Naming > Safety check): finds another plugin that renames files on scene updates (renamerOnUpdate and relatives) and then refuses to move files unless you confirm; also checks that target folders are inside a Stash library, that the formats cannot give every file one name, the Whisparr scope, and whether moved files were moved again by something else.

## 0.196.0
- Settings > Import & Naming > Naming: the movie part is headed "Movies/Groups".

## 0.194.0
- The movie layout is a template (Settings > Import & Naming > Naming > Movies/Groups): folder and file format with the tokens {Movie Title}, {Movie Year}, {Part Number}, {Studio Title}, {Quality Full}, {Source}, {Resolution}. The defaults give the layout of earlier versions.

## 0.193.0
- Modular naming: optional parts `< >`, replace-words rules (text / word / regex), tag folders (you choose which tags get a folder; the list order is the priority), tokens {Release Year}, {Source}, {Resolution}, {Tag Folder}, and a live example under the format fields.

## 0.192.0
- File and folder names stay within the file system's 255-byte limit: only the title is shortened.

## 0.191.0
- "Organized" hook: marking a scene Organized in Stash can move/rename it (off / preview / on, default off).

## 0.190.0
- Import folder: grouped movie scenes (one Stash group with a ThePornDB movie link, or marked Organized) are placed into the film layout.

## 0.189.0
- A download rejected for its file (too small, unreadable) blocks only that release name, not its other encodes.

## 0.188.0
- An open search panel is no longer closed by live updates of the list.

## 0.187.0
- Prowlarr text searches no longer filter by category on the server (some indexers file results under sub-categories); the XXX range is filtered locally.

## 0.186.0
- "Add to Wishlist" no longer fails when Whisparr does not know a very new scene (the sidecar searches on its own).

## 0.185.0
- The top-bar entry is one icon among Stash's utility icons. With the separate [Plugin Menu](https://github.com/northwindlab/stash-plugin-menu) plugin installed, this plugin registers itself in that menu (with the activity dot); without it a plain icon is drawn.

## 0.183.0
- Missing from Catalog: filter by co-performer (text field with a list of the other performers in the scenes).

## 0.182.0
- Missing from Catalog: scene pairing filter (B/G, G/G, B/G/G ...) and a pairing badge per row.

## 0.181.0
- Review > Identify Scene: "Move to _UNMATCHED" also removes the review tag, so the scene leaves the list at once.

## 0.180.0
- Backup & move: upload an export file from the browser (drop area), over a WebSocket.

## 0.179.0
- First-start setup guide: walks through the connections, search, download client, quality and content once.

## 0.178.0
- `SRM_DEV_MODE=1`: a development copy that runs no background jobs.

## 0.177.0
- INSTALL.md and a generic compose example; quiet start of a fresh installation.

## 0.176.0
- No search when the provider lookup fails.

## 0.173.0 - 0.175.0
- Backup & move (export / import of watchlist, releases, movies, decisions, settings); fixes in the release identity check used by the blocklist.

## 0.165.0 - 0.172.0
- Per-page dismiss, scene-import readability check, Whisparr status on movie rows, "Dismiss & delete group", Maintenance lists, "Unidentified scenes" page with StashDB fingerprint check, Review fixes.

Earlier versions: the foundation (watchlist, scan, releases, calendar, search, hand-off, import, maintenance pages).

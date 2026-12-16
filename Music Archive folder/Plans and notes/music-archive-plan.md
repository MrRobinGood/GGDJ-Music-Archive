# GG-DJ Music Archive: plan, decisions and handoff

Updated 29 Nov 2026 (Bangkok time). Paths updated 1 Dec 2026, when the Music Archive folder was made.

## Start here tomorrow

1. **Robin has not deployed the latest changes yet.** They are in the site folder on the Mac. Double-click "Deploy to Pair.command" once. This puts live:
   - the subtitle "GG-DJ is my name when I play music. These are all the Spotify playlists I made since 2020."
   - Browse by with only Style and Artists (Year and Place are gone)
   - the "Artists in this one" block on every playlist page
   - tracks.json in /music/ (the saved track lists)
2. After deploying, open robingood.com/music/ and check the Artists tab, one playlist page, and the link from an artist back to their playlists.
3. Then choose what to work on next from "Open items" below. The DJ sets section (below) is the current focus.

## The bigger picture (Robin, 29 Nov 2026)

robingood.com/music grows from Spotify playlists into Robin's whole music world, one shelf per source, added over time:
1. Spotify playlists (live now)
2. DJ sets: Mixcloud first, then the recordings on his drives once he checks which are publishable
3. Cassettes from his teens and early 20s (he is converting them to MP3 and photographing them)
4. SoundCloud
5. His music downloads collection

He wants to stop depending on Mixcloud (he pays for Pro and may stop). Plan: host on his own site what he can, back up on GitHub what fits there.

## DJ sets from Mixcloud (started 29 Nov 2026)

- **Account:** mixcloud.com/OfficialGGDJ (Pro). Robin's Chrome must be signed in as OfficialGGDJ, not as RobinGood (that account has 0 shows and gets hidden track lists).
- **Data pulled:** djsets.json, saved to Robin's Mac at ~/Downloads/djsets.json. 33 uploads: 31 live sets plus 2 short tracks ("La Puerta Azul Es el Lugar" and its "Dub c" version, about 4 min each). 1,128 tracks with start times. 96.9 hours in all. Each set has title, slug, url, upload date, seconds, plays, favorites, listeners, tags, hosts, all cover sizes, cover color, description and tracks [{t, artist, title}].
- **Venues:** Salma 12, La Puerta Azul 11, Tribu 5, Barbarossa 2, Amaité 1, Nomade 1, Mittoz (Soulbox Rooftop) 1. From Aug 2021 to July 2024, all in Holbox.
- **Gaps:**
  - No track list on Mixcloud: Puerta Azul 18 Nov 2023, Salma July 2023 (Deep Funky House, Deep Funky House 2, Deep In Your Funky Soul), Cosmic Vibes at Nomade. Could be rebuilt from Rekordbox/Serato history.
  - Barbarossa 29 Aug 2021: tracks but no times.
  - 4 unpublished drafts on Mixcloud. 3 look like earlier copies of live sets (Puerta Azul 2 Apr 2023, Salma 3 Nov 2022, Salma warm-up 29 Oct 2022). 1 is not online anywhere: "Beach House - GG-DJ and Kooler DJ set at La Puerta Azul - Sunday Feb 26th 2023", 3:01:18.
  - Salma 9 Nov 2022 description says "2002", a typo for 2022.
- **Original files:** matched in Dropbox /GGDJ/DJ-sets-recordings. Full list, plus about 15 recordings never put on Mixcloud and 5 Zoom recorder Friday nights from 2021: djsets-file-matches.md.
- **How the data was got:** public list from api.mixcloud.com/officialggdj/cloudcasts/. Track lists from a POST to app.mixcloud.com/graphql, run in Chrome on mixcloud.com while signed in as owner, with credentials:'include' and the csrftoken cookie as x-csrftoken. Query: cloudcastLookup(lookup:{username,slug}){sections{... on TrackSection{artistName songName startSeconds}}}. The public API returns empty sections. The browser tool returns only about 1,000 characters, so build the file in the page and save it with a Blob download, then pick it up from Downloads.

### Design picks (Robin, 29 Nov 2026)

Canvas with all rounds: claude.ai/artifact/LvBishTZicosfbtGAfzDm2

- **Music home:** wood shelves, one per source (artboard 9, from 2). Robin also liked tabs (1) but they stand out too little. Each shelf shows a handful of covers and a "See all" link to that source's own page.
- **Name:** "Recorded DJ sets". Never "31 nights": Robin played hundreds of nights, these are only the recorded ones.
- **All sets page:** night log with a small poster in each row and place filters (artboard 10, from 4 + 5). Posters are used when listing the whole catalog.
- **One set's page:** the light two-column layout of 7 (cover, place and date, description, play button, poster on the left, track list with click-to-jump times on the right), plus the night line from 8 (one bar per track, tap to jump) and 8's bottom buttons: Earlier night, Next night at the same place, Surprise me. Artboard 12. Robin did not like the rest of 8 or the dark combined 11.
- **Dropped:** venue map (6). Crates by venue (3) not chosen.
- **Facts checked:** Puerta Azul "20230918" file is 18 Nov 2023 (poster GG DJ Puerta Azul 20231118-19.png). Mittoz "20120313" file is 13 Mar 2022. The 24 Sep 2021 Tribu set: best guess ZOOM0001_Tr1.WAV, to confirm by length (3:12).

### Hosting the audio (looked at, not decided)

- Size: the 31 published originals are about 7 GB as m4a. One full 3-hour play is about 250 MB, so 1,000 plays a month is about 250 GB of traffic.
- Pair shared plans have fixed monthly bandwidth. Check Robin's own plan.
- Cloudflare R2: $0.015 per GB a month, first 10 GB free, no charge for traffic. Best fit for the audio. Pages stay on robingood.com.
- Internet Archive: free and permanent, good as a backup. Takes down music on complaint.
- GitHub: pages, covers and track lists only. Files too big for the audio.
- **Licensing, for Robin to weigh:** Mixcloud pays licensing for DJ mixes. His own site has none. Three choices offered: host all and accept the small risk, keep Mixcloud for plays with his own page as the home, or self-host only what he is sure of.

## Paused on 26 Nov 2026 (Robin's decision)

- **Passages from Sublime and robingood.com, one or two per playlist.** I gathered 111 passages into a Sheet with Keep and Drop buttons (claude.ai/artifact/SsFFWVAEy9d8mxDpsTa6rE). Robin read them all and found no good fit. Paused for now. The Sheet and the pool files are kept in case he comes back to it.
- **Photos picked by cover color.** I tested two covers (Jupiter and Punta Coco) against about 3,000 Google Photos. The colors matched, but the picks were random and had no taste. Jupiter's picks were mostly faces, because skin is close to terracotta. Punta Coco's were mostly beaches, the same subject as the cover. Robin's view: this only works if he makes his own selections or collages first. Paused.
- If either comes back, start from Robin's own selection, not from a search over his whole library.

## Where it lives

- **Main page:** robingood.com/music/
  - Files are in Dropbox/RobinGood.com/Site for Pair 2026-09-20/robingood-com/music/: index.html (with the playlist data and artist data inside), tracks.json, assets/wordmark.svg, covers/ (150 px copies), cover-sources.json.
  - Uploaded with "Deploy to Pair.command". It is also listed in sitemap.xml.
  - Look: --paper #F7F4EE, --ink #1D1B18, --accent #A8481F, --wood #2A2420, --wood2 #4A3E35, --cream #F3EEE6. Fonts Inter Tight (headings, labels) and Source Serif 4 (body).
- **Everything else for the project:** Dropbox/RobinGood.com/Music Archive/ (see START HERE.md there).
- **Early backups, now in Music Archive/Working files/** (until 1 Dec 2026 in RobinGood.com/Claude outputs/):
  - music-archive-v1.zip (the first version)
  - music-archive/index-before-artists.html (the page before the artist change)
  - music-archive/patch_artists.py and artists.json (what made the artist change)
- **Safe twin on GitHub:** github.com/MrRobinGood/GGDJ-Music-Archive, live at mrrobingood.github.io/GGDJ-Music-Archive/. Two jobs run there:
  - **Every Wednesday:** it copies what changed on robingood.com/music into docs/, saves full-size covers, and asks web.archive.org to keep a copy of the main music pages.
  - **On the 2nd:** it saves every playlist's track list from Spotify into docs/tracks.json. It needs no Spotify account.
  - Both jobs can be started by hand from the Actions tab.
  - Since 1 Dec 2026 the copy job runs every Wednesday and copies every file named in robingood.com/music/backup-files.txt (written by Deploy to Pair), plus data/published.json and data/plays.json. It never deletes. The repo also holds "Music Archive folder/" (the Dropbox project folder, without listener submissions, old api code or the deploy script copy). Deploy to Pair zips it to music/backup/music-archive-folder.zip on Pair (noindex), and the weekly job unpacks it.
- **Podcast archive:** it stays on GitHub. A robingood.com/podcast copy is not done.

## Decided

- **Title and subtitle:** "GG-DJ Music Archive". Under it: "GG-DJ is my name when I play music. These are all the Spotify playlists I made since 2020." Never change Robin's copy without asking him first. (The subtitle will need Robin's new words once DJ sets and other sources join.)
- **Home page order:**
  1. Title and search
  2. The 10 most saved
  3. Browse by (Style, Artists)
  4. Playlist series
  5. All 66 playlists
  6. Link to the full list
- **Artists tab:** shows the 40 artists who appear in the most playlists, with Hotmood first (19 playlists). Click one and their playlists open below. There is no A to Z list. Robin did not want one.
- **Playlist page:** cover, full Spotify description, Spotify player, "Artists in this one" (up to 5, each showing "also in N other playlists" and linking to them), "If you like this one", and Surprise me.
- **Popularity:** dropped. 28 of the 66 playlists have 0 saves, and Spotify gives no popularity number through the route I use. The "most saved" strip is enough.
- **Year and Place:** removed from Browse by. Robin's reasons: "music has no time", and the places don't mean much.
- **Which playlists are in:** at least 10 songs, except the 3 public GG All Stars track lists. 66 playlists, all public.
- **Styles:** Deep House, House, Soul Jazz and Soulful House, Funk and Disco, Chillout and Lounge, 80s and Oldies, Latin and Afro, Italian.

## Track data

- docs/tracks.json on GitHub, with a copy in the site's music/ folder. It covers 66 playlists, 2,251 tracks and 1,555 artists, each track with title, artists, seconds and Spotify id.
- In Spotify's data, the artists of one track are separated by a comma followed by a non-breaking space. Names like "Earth, Wind & Fire" use a normal comma. Split on the non-breaking one only.
- The track lists are saved but not yet shown on the page. A "Track list" block on each playlist page would be easy to add.

## Where things are

- **Cover originals:** Dropbox /Spotify Playlists/New Covers Spotify Playlist, /Spotify Playlists/Playlists Covers, /images.
- **Playlist videos:** Dropbox /Spotify Playlists/Video Definitivi.
- **Gig posters:** Dropbox /GGDJ/Promos (499, named "GG DJ <Venue> <yyyymmdd>.png").
- **DJ set recordings:** Dropbox /GGDJ/DJ-sets-recordings (main), /GG-DJ/DJ Sets (a few copies).
- **Data:** playlists-archive-data.json and spotify-playlists-inventory.tsv (in the Claude project), ~/Downloads/djsets.json (Mixcloud sets), djsets-file-matches.md.

## Open items, to pick from

1. DJ sets: build the real pages from the design picks (shelves home, Recorded DJ sets log, set page). Then decide hosting for the audio and match posters to each set by date.
2. Show each playlist's track list on its page, using tracks.json.
3. Videos from Video Definitivi on playlist pages.
4. Passages and photos, only if Robin brings his own selection.
5. A robingood.com/podcast copy of the podcast archive.

## Tips for the next session

- **Track lists:** the Spotify web player shows only about 24 rows to a script. The embed page (open.spotify.com/embed/playlist/ID) has the full track list in its data. Only GitHub Actions and Chrome can reach Spotify. The workspace and the Mac shell cannot.
- **Google Photos thumbnails:** they need fetch with credentials:'include'. Without it you get a gray placeholder.
- **Style:** write to Robin in short, plain sentences. Offer several rough design options for him to pick from.

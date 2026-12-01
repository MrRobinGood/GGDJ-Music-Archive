# Recorded DJ sets page: build status

Updated 30 Nov 2026.

## Version numbers (Robin's rule, 29 Nov 2026, for the whole music archive and every artifact we make)

- Format: one digit, dot, two digits. Start 0.01, then 0.02 ... 0.99, then 1.00.
- Shown at the bottom of every music archive page: "GG-DJ Music Archive · Robin Good · Version 0.xx".
- Bump it by 0.01 on every upgrade, on all music pages together (music/index.html home, music/sets/index.html, music/influences/index.html).
- Current: **0.40** in the folder (30 Nov 2026), 0.39 live until Robin deploys. Copy of 0.39 kept in Music Archive/Design history/Music archive 0.39 (saved from to_delete)/ (until 1 Dec 2026 in Site for Pair 2026-09-20/_to_delete/music-0.39/).

## 0.40 changes (30 Nov 2026)

- Set page: poster column 470 px (400 px under 1000 px wide). Photos two per row, cropped 4:5 in the grid, full photo in the lightbox.
- List page: play button uses an SVG triangle, centred. Each card has a round arrow icon at the top right, and the title gets an underline when you hover the card, so people see the card opens the set page.
- Music home: "See all the sets / playlists / timeline" links now sit right after each shelf title, after a dash, underlined. More space between shelves. My Musical Influences is now a shelf of 13 period cards (years, name, three artists), each opening the timeline. Cassettes sits in a dashed box with a "Coming soon" badge.

## Where things are (keep it all here)

- Everything for the live music site lives in Dropbox/RobinGood.com/Site for Pair 2026-09-20/robingood-com/music/. Home: music/index.html (shelves: Recorded DJ sets, Spotify playlists, My Musical Influences, Cassettes coming). DJ sets: music/sets/index.html. Influences: music/influences/index.html. Photos: music/sets/photos/<slug>/. Posters: music/sets/posters/<slug>.jpg.
- Do not leave prototypes or extra files inside the live site folder: "Deploy to Pair.command" uploads the whole robingood-com folder. Old versions and prototypes go to Music Archive/Design history/. Test files go to Site for Pair 2026-09-20/_to_delete/ (outside robingood-com).
- To go live: double-click "Deploy to Pair.command" in Site for Pair 2026-09-20, press Enter, wait for DONE.
- The built-in browser cannot open the local files. Check changes on the live site after deploy (add ?v=NN to skip the cache). Test logic with jsdom in device_bash (~/jt). Visual checks: stage the pages and render with Chrome + Playwright in the cloud workspace.

## The page

- **List page, card B3:** big cover (380 px), dark wood sleeve card: round orange play button next to the short title, round arrow "open" icon at the right, "With <artists> and more", date / place / length lines, then a photo row (up to 6 thumbs, "+N" if more). Label "Photos (and videos) from that day", or "from that week" when photosWhen:'week'. On phones (under 600 px) the title is 28 px and the play button 46 px.
- **Play from the list:** the play button opens a player bar fixed at the bottom of the screen (Mixcloud mini widget), with cover, title, place/date, a link to the set page and Close. Pressing the same button again pauses (pause icon while playing). The rest of the card opens the set page. Opening any set page closes the bar.
- **Remembered position:** each listener's browser stores where they stopped in each set (localStorage key ggdj-pos, saved every 5 s, cleared under 30 s or in the last minute). The set page then shows an orange "Carry on from 47:31" button under the player. The list play button starts from the saved spot.
- **Set page:** left column (470 px from 0.40): cover + Mixcloud player on top, then the photos underneath, two per row, captions under each photo. Right column: meta, title, description, true-length strip, one-column click-to-jump track list. On phones (under 820 px) the order is cover + player, track list, then photos. Lightbox unchanged.
- **Data:** workspace sets-data.json (31 sets) is embedded in the page. Photo items: {t,f} for a photo, {t,v,p} for a video, optional c caption.

## Photos pass (done 30 Nov 2026)

- 26 of 31 sets have photos Robin picked himself in Google Photos.
- Files: N.jpg (1080 px), N-t.jpg (240 px square), N.mp4 (540/960 wide, crf 29) + N-poster.jpg. 97 MB in total.
- Skipped, no photos: Salma Jun 17 2022, Barbarossa Mar 25 2022, Salma Oct 12 2021, Tribu Sep 24 2021, Barbarossa Aug 29 2021.
- Special cases: Funky Saturday Feb 10 2024 uses Feb 8 + Feb 9 items ("week"). Tribu Apr 2 2022 adds two Mar 27 items ("week"). Mittoz Mar 6 2022 has an Oct 6 2021 rooftop photo with a caption saying so. Captions on Tribu May 14 2022 (Kaiman, Cesar Nato Hernandez) and Salma Jul 13 2023 (program).

## Posters (done 30 Nov 2026)

- 29 of 31 copied from Dropbox /GGDJ/Promos. Used as the cover on the list cards and in the player bar.
- File names use the slug without accents. The page strips accents when it builds the poster path.
- No poster: Puerta Azul Aug 11 2023 and Puerta Azul Jan 15 2023.

## Still open

- **Deploy 0.40** and check on the phone too.
- **Idea, not built:** keep the music going in the bottom bar when you leave a set page.
- **Captions:** guest names for Funky Saturday, and anywhere else Robin gives words.
- **Two missing posters** if Robin finds them.
- **Mixcloud check:** GitHub Actions job in MrRobinGood/GGDJ-Music-Archive, twice a year, emails Robin if a set is gone.

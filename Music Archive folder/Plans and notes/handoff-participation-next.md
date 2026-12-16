# Handoff: participatory features and next steps (updated 1 Dec 2026, 19:45)

Read this first, then claude/participation-plan.md, claude/influence-timeline-draft.md, claude/djsets-build-status.md, and the project preferences in memory.

## Deploys

Robin started a deploy at about 19:15 Bangkok (music 0.47 + home 1.158). 0.48 was built after it, so it needs ONE MORE deploy. After that: check /music/influences/ (orange names, panel), a set page (flag, "Your comment on this musical moment"), /music/my-crate/, the home link. Then Robin marks one real moment on his phone, publishes it from the email with "This is my own moment" ticked, and checks the orange tick.

## "Mark this moment": BUILT in 0.47

Robin picked from canvas https://claude.ai/artifact/6hvWVofo6T9rT2NkFE6Um8: 2 (flag riding the play head on the strip), 5 (ticks with words on hover/tap), 9 (his own moments orange, signed GG DJ), 10 A (count on set cards), B (share link #s-<set>&t=<sec>), C (email with "Listen at"). Left out 8 (peaks bar) until people use it.
- Code: sets/index.html, object `MO` (init, pos, ticks, bub, share, box), CSS block "0.47: Mark this moment". Lane `.ml` sits right above `.strip` (class `os`), or with its own thin base bar when a set has no timed strip.
- Wording (Robin, 0.48): box title "34:12 · Mark this moment with your own words", field "Your comment on this musical moment".
- Mailbox: type `moment` in RG_TYPES, fields set, at (seconds), track, text up to 120. rg_mt() in _lib.php. moderate.php: rg_what(), "Listen at" link, checkbox "This is my own moment" sets `dj:true`.
- Set page hash: #s-<set>&t=<sec>[&w=track]. w=track says "where this track starts", otherwise "the moment someone shared with you".
- Not yet tested live with real Mixcloud.

## Play the influence artists: BUILT in 0.48

- tools/build_influences.py `plays()` matches every artist (split on " · ") against music/tracks.json (only playlists published on the music home) and set track lists (artist split on , & feat ft x vs presents). Writes plays/pls/sts into the influences page JSON at every deploy. 109 of 162 playable.
- influences/index.html: `nm()` makes orange buttons, `artist()` opens bottom panel #ap (sticky top with Spotify track embed, sets first with time links to ../sets/#s-..&t=..&w=track, then playlists with up to 3 tracks + "Open the playlist").
- Short names checked by Claude and look right: Mina (real Mina tracks), Chic, Chicago, Pinto (in one set). Robin may still spot a wrong match.
- Possible later: a way in the EDIT ME file to stop one name from linking, if a wrong match shows.

## Influences edit from one text file

"My Musical Influences - EDIT ME.txt" next to Deploy. See claude/influence-timeline-draft.md. Open: Robin to confirm Latin spellings and whether the 12 Latin names repeated under three ages is fine.

## Still open from before

- Fill Listener tracks (Robin's 5 to 10 picks as "GG DJ", then 3 to 6 friends, Claude writes the message).
- Share texts for "I was there", one per set.
- Missing track lists via djay Pro .csv exports (5 sets, plus times for 29 Aug 2021 Barbarossa).
- Optional: published.json to GitHub backup.

## How to work with Robin (short)

- Plain, short sentences, small words. No long dashes, no semicolons, no "it's not X, it's Y". Never "move" for a step or "land" for an idea working.
- Visual work: several rough options first, he picks and mixes. He said "one thing at a time".
- Every upgrade: bump version (music 0.51 next, home 1.159 next), copies of previous pages in Dropbox/RobinGood.com/Music Archive/Design history/, CHANGELOG.md entry, Robin deploys.
- Live site files stay in Dropbox/RobinGood.com/Site for Pair 2026-09-20/robingood-com/ (the deploy uploads that folder). Everything else for the music project (design history, notes, working files, listener backup) goes in Dropbox/RobinGood.com/Music Archive/. Read its START HERE.md.
- 1 Dec 2026: 0.49 deployed. 0.50 (round buttons on set cards line up, drawn + and tick in crate.js) built, waiting for Robin's deploy. GitHub twin now holds everything, updated every Wednesday from backup-files.txt and music/backup/music-archive-folder.zip (both made by Deploy to Pair).

## Lessons

- Stage under a new folder name each time, check sizes after device_commit_files.
- Edit "Deploy to Pair.command" with python, then chmod 755.
- Clickable things on set cards need position:relative and a z-index.
- Never a literal "</script>" inside an inline script.
- The cloud workspace can't reach robingood.com, Mixcloud or Spotify. Test set pages with a fake Mixcloud.PlayerWidget (add_init_script) and the PHP with `php -S`. Check the live site in the built-in browser.
- In the moments lane, the flag's pole and button body have pointer-events:none, or they cover the ticks.
- Patch scripts: when a match fails halfway, earlier files in the same script may already be written. Check before re-running.

# Taking part in the music world: plan and handoff

Written 30 Nov 2026. Robin picked four ideas, built one at a time: 1 "I was there", 2 "Listener tracks", 4 "My crate" (built before 3, Robin agreed), then 3 "This is where it took off". Ideas Know this track, Ask the DJ, Guest shelf, cassette stories are parked.

Why: this is the second half of Robin's "personal world" idea. The archive already lets people explore. These let them take part.

## Status (1 Dec 2026, evening)

- **Step 0 mailbox: LIVE** (0.41).
- **Step 1 "I was there": LIVE** (0.42). Robin has not yet sent a real test from his phone.
- **Step 2 "Listener tracks": LIVE** (0.43). Nothing published yet. Waiting on Robin: his 5 to 10 first picks (sent through the form as "GG DJ"), and 3 to 6 friends to ask (Claude writes the message). Lookup of real links not yet tested live.
- **"My crate": BUILT in 0.44, waiting for Robin's deploy.** Tested in Chromium: keep from set list, set page pill, track line, playlist card and page, listener track; crate page with sleeves, pulled-out record, play bar, take out; share link with name opened in a fresh browser, "Keep them all"; empty crate; welcome-back shelf.
- **Next: "This is where it took off"** (mark a moment in a set). Start with rough design options.
- Email goes out through Robin's own Gmail (app password "robingood music", stored only on Pair in music/data/smtp.php). Every try logged in music/data/mail.log (shown on ping.php).
- Lessons: stage files under a new folder name each time (api2, lt5, crate7…) and check sizes on the device after device_commit_files. Edit Deploy to Pair.command with python, then chmod 755. On the sets list the card title link covers the whole card: anything clickable on a card needs position:relative and a z-index. Never write a literal "</script>" inside an inline script (write "<\/script>").

## Ground rules (from Robin)

- Nothing goes public before Robin approves it. He gets an email for every submission.
- Pages must never look empty. An empty page gets no one to take part.
- No links back to contributors' sites for now. A name, or "anonymous", and their words.
- Version number bumps on every music page with each step (see djsets-build-status.md). Copies of the previous version go to Design history.

## Filling the empty Listener tracks page (decided)

- Robin's own first picks, signed "GG DJ", sent through the form and published by him.
- Picks from 3 to 6 real friends, asked by message with the link robingood.com/music/listeners-tracks/#send.
- The line "This shelf just opened. The first picks are mine and a few friends'. Yours could be next." hides by itself at 12 tracks.

## Step 0: the mailbox

Files in robingood-com/music/api/: `_lib.php` (helpers, upload handling, `rg_lookup()` for YouTube/Spotify/SoundCloud/Mixcloud links, Gmail SMTP), `ping.php` (test page, `?mail=1`), `setup-mail.php`, `submit.php`, `lookup.php`, `play.php`, `moderate.php` (item page, `?list=1&key=`, `?manage=1&key=`). music/data/ lives only on Pair, closed to the web except published.json, plays.json and data/media/. The deploy never uploads music/data and copies it down to Music Archive/Listener submissions backup (until 1 Dec 2026: Website Operations/Music submissions backup). Still open: published.json to the GitHub copy.

## Step 1: "I was there" (LIVE in 0.42)

- Open card + empty photo frame on each set page (canvas https://claude.ai/artifact/CGyhLmczn1kogSm2aqnN8u).
- Not done yet: share texts for the Holbox WhatsApp groups / Instagram (@officialGGDJ), one per set.

## Step 2: "Listener tracks" (LIVE in 0.43)

- /music/listeners-tracks/, crate rows; home shelf in card-wall look at 5+ tracks; invitation at the end of set and playlist pages and in the bottom player (canvas https://claude.ai/artifact/QM6owJdvRq2FGj1a9MVeye).
- Invitation text: "Got a cool track you'd like me to hear? Send me a link. I'll check it out, and if I like it, it shows up within 24 hours on Listener tracks." Claude flagged that "24 hours" is a promise; easy to change later.

## Step 4: "My crate" (BUILT in 0.44)

- Robin picked boards 3 (keep a track inside a set), 5 + 4 (wooden crate on top, list by kind under it), 7 (shared crate), 8 (welcome-back shelf, empty crate). Canvas https://claude.ai/artifact/T8eGecgPKxekiiRq13FAKR, copy in Design history/My crate.
- music/assets/crate.js on every music page: `Crate.btn(item, {label, dark, small})`, `Crate.all()`, `add`, `remove`, `toggle`, `paint`. Saved in localStorage "ggdj-crate". Item: {k: set|trk|pl|lt, id, ts?, t, s, c (cover), e (Mixcloud key or embed url), at}.
- music/my-crate/index.html (noindex). Share link: my-crate/#c=<base64url of [[k,id,ts?],…]>&n=<name>. The page looks up titles and covers by fetching ../sets/ and ../ (their `<script id="data">` JSON) and ../data/published.json.
- The crate lives in one browser only. Phone and laptop each have their own. The share link moves it.

## Later, step 3: "This is where it took off"

- On a set page, a small "Mark this moment" button by the player. It takes the current time and three to six words.
- Published marks show as small ticks above the track strip, with the words on hover/tap. Same mailbox, same moderation (add type `moment` to RG_TYPES).

## Order of work

Steps 0, 1, 2 live. My crate built (deploy pending). Then "This is where it took off". Meanwhile Robin fills Listener tracks with his picks and friends'.

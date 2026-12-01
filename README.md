# GG-DJ Music Archive

Robin Good's music world: the Spotify playlists, the recorded DJ sets with photos and posters, his musical influences, the tracks listeners send him, and My crate. GG DJ is the name Robin Good uses when he plays music.

- The main site lives at **https://robingood.com/music/**
- This repository is its safe twin. GitHub Pages publishes the copy in `docs/` at https://mrrobingood.github.io/GGDJ-Music-Archive/

## What is in here

- `docs/`: a full copy of robingood.com/music. Every page, the set photos and videos, the gig posters, the track lists, the published listener tracks, and a full-size copy of every playlist cover.
- `Music Archive folder/`: a copy of the project folder from Robin's Dropbox (RobinGood.com/Music Archive). The design history of every page, the plans and notes, and the early working files.
- `scripts/` and `.github/workflows/`: the jobs that keep this copy up to date.

## What is not in here, and why

- The DJ set recordings themselves (about 7 GB). They are too big for GitHub. They stay in Robin's Dropbox, and the sets play through Mixcloud.
- The mailbox code (`music/api/`) and what listeners send in. The code only works on robingood.com, and the submissions hold other people's names and messages.

## How it stays up to date

1. Robin changes the site only in his site folder, `robingood-com/`, and uploads it with "Deploy to Pair". The deploy also writes `music/backup-files.txt`, a list of every music file.
2. Every Wednesday GitHub reads that list from robingood.com and copies each file into `docs/`. It saves only what changed. It never deletes anything.
3. When something changed, it asks the Internet Archive (web.archive.org) to keep a copy of the main music pages.
4. Every day a second job saves every playlist's track list from Spotify into `docs/tracks.json`. Each "Deploy to Pair" takes that fresh file back into the site, so a track Robin adds on Spotify shows in the archive search after his next deploy.

The `Music Archive folder/` is not part of the website. So each deploy also sends a zip of it (without the private parts) to robingood.com/music/backup/, a spot no page links to and search engines are told to skip. The Wednesday job unpacks it here. Nobody has to remember to upload it.

You can start a copy by hand: Actions, then "Copy the music archive from robingood.com", then Run workflow.

The pages in this copy tell search engines that the main version is on robingood.com, so the two are not counted twice. The parts that need robingood.com (sending a track, "I was there", marking a moment) do not work in this copy. Everything you can read, look at and play does.

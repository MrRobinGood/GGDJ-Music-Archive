# GG-DJ Music Archive: start here

Everything for robingood.com/music lives in this folder, or is pointed to from here.
Set up on 1 December 2026.

## What is in this folder

- **Design history/**: every design, prototype and old page version we made, one folder per part of the site. Never delete these.
  - DJ sets and music home
  - Music influences timeline
  - Suggest a track page (Listener tracks)
  - I was there box
  - My crate
  - Mark this moment
  - Music archive 0.39 (an old version, saved from the to_delete folder)
- **Plans and notes/**: the plans, decisions and handoff notes for the project. The same notes also live inside the Claude project "Robin Good's Music Archive".
- **Working files/**: early versions, data and scripts from the first builds. Also a copy of the deploy script from before this folder existed.
- **Listener submissions backup/**: a copy of what people send through the music pages (Listener tracks, I was there, marked moments). Every time you double-click "Deploy to Pair", it pulls a fresh copy down from Pair into here.
- **DJ set recordings/**: a note saying where the original recordings are.

## What stays outside this folder, and why

- **The live pages**: Site for Pair 2026-09-20/robingood-com/music/
  They have to stay there. "Deploy to Pair" uploads that whole folder to robingood.com. If they were here, the deploy would miss them.
- **Your influences list**: Site for Pair 2026-09-20/My Musical Influences - EDIT ME.txt
  Edit it in TextEdit, save, double-click Deploy. The deploy reads it from next to itself.
- **The script that builds the influences page**: Site for Pair 2026-09-20/tools/build_influences.py
- **The change log**: Site for Pair 2026-09-20/CHANGELOG.md (music versions are the entries that start "Music archive").
- **Snapshots made by every deploy**: Website Operations/Version Archive/ (the whole site, music included, one folder per deploy).
- **Big original files** (too big to copy here, see DJ set recordings/README.md):
  - DJ set recordings: Dropbox /GGDJ/DJ-sets-recordings (main), /GG-DJ/DJ Sets (a few copies)
  - Gig posters: Dropbox /GGDJ/Promos
  - Playlist cover originals: Dropbox /Spotify Playlists/New Covers Spotify Playlist, /Spotify Playlists/Playlists Covers, /images
  - Playlist videos: Dropbox /Spotify Playlists/Video Definitivi

## Backups

- **Dropbox**: this folder, the live pages and the Version Archive are all in Dropbox, with Dropbox's own file history.
- **GitHub twin**: github.com/MrRobinGood/GGDJ-Music-Archive, public page at mrrobingood.github.io/GGDJ-Music-Archive/
  Since 1 Dec 2026 it holds a full copy of robingood.com/music (every page, set photos and videos, posters, track lists, published listener tracks, full-size covers) in docs/, and a copy of this folder in "Music Archive folder/".
  Every Wednesday GitHub copies whatever changed on robingood.com/music. It uses music/backup-files.txt, a list of files that "Deploy to Pair" writes each time.
  Kept off GitHub on purpose: the DJ set recordings (too big), the listener submissions (other people's names and messages), the mailbox code and the deploy script (server and email details).
  This folder goes to GitHub by itself too: every "Deploy to Pair" sends a zip of it (without the private parts) to robingood.com, and the Wednesday job unpacks it on GitHub. Nothing to remember.

## How to open the site files

The pages need a web server to work fully. Look at them live on robingood.com/music after a deploy.

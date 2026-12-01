# My Musical Influences: page status

Updated 1 Dec 2026 (version 0.46).

## The one place to edit (NEW in 0.46)

- All names, kinds of music and ages of Robin's life now live in ONE text file on his Mac: Dropbox/RobinGood.com/Site for Pair 2026-09-20/My Musical Influences - EDIT ME.txt.
- Robin edits it in TextEdit, saves, double-clicks "Deploy to Pair". The deploy first runs tools/build_influences.py, which rewrites the page JSON (music/influences/index.html, `<script id="data">`) and the 13 influence cards on the music home. If a line is wrong it stops and names the line.
- Rules of the file: `## years · name` (add `· DJ`) = an age of his life, `=` lines under it = the kinds of music then. In the second part, `=` starts a kind, `-` lines are artists, `|` = new column. Ages are worked out from the years (born 1957). Plain ' becomes ’.
- A kind of music can sit under several ages (first used for Afro-Latin / Salsa).
- `python3 tools/build_influences.py --check` only checks. `--export` rewrites the text file from the page (overwrites Robin's file, use with care).
- claude/influences-kinds-of-music.md in this project is now only an old copy. The text file wins.

## The page

- URL: robingood.com/music/influences/. Three views by hash: #timeline (River), #shelf, #artists (Every artist).
- Design history: Dropbox/RobinGood.com/Music Archive/Design history/Music influences timeline/ (until 1 Dec 2026 it was under Site for Pair 2026-09-20/Design history/). Canvas: https://claude.ai/artifact/4gYXvoFpEocC6iyXLgwxcV.

## Open

- Afro-Latin / Salsa shows its 12 names in full under three ages on the River, so the same names repeat three times. Robin to say if that is fine or if later ages should show a short line instead.
- Spellings Claude fixed in Robin's Latin list, to confirm: Rubén Blades, Héctor Lavoe, Willie Colón, Ray Barretto, Mongo Santamaría.
- "On Music Cassettes" is Claude's name for period 2. "GGinternational" capitals to check.
- Text only for now. Artist pictures later, only with clear rights.

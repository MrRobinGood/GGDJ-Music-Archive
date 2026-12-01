import sys, re
p, ajson = sys.argv[1], sys.argv[2]
h = open(p, encoding='utf-8').read()
A = open(ajson, encoding='utf-8').read().replace('</', '<\\/')

def rep(a, b, count=1):
    global h
    n = h.count(a)
    if n != count:
        sys.exit('expected %d of %r, found %d' % (count, a[:60], n))
    h = h.replace(a, b)

# 1. the artist data, right after the playlist data
if 'id="artists"' not in h:
    i = h.index('<script type="application/json" id="data">')
    j = h.index('</script>', i) + len('</script>')
    h = h[:j] + '\n<script type="application/json" id="artists">' + A + '</script>' + h[j:]

# 2. a second tab
rep("const TABS = [\n  ['style', 'Style', 'what it sounds like']\n];",
    "const TABS = [\n  ['style', 'Style', 'what it sounds like'],\n  ['artist', 'Artists', 'the 40 I play most']\n];\nlet AR = { top: [], map: {}, pl: {} };")

# 3. groups for the artist tab
rep("  const map = {};\n  D.forEach(p => { const v = val(p, state.tab); (map[v] = map[v] || []).push(p); });",
    "  const map = {};\n  if (state.tab === 'artist') AR.top.forEach(a => { map[a] = AR.map[a].map(id => D.find(x => x.id === id)).filter(Boolean); });\n  else D.forEach(p => { const v = val(p, state.tab); (map[v] = map[v] || []).push(p); });")
rep("  const picked = state.sel != null ? D.filter(p => val(p, state.tab) === state.sel).sort(byDate) : [];",
    "  const picked = state.sel == null ? [] : state.tab === 'artist' ? (AR.map[state.sel] || []).map(id => D.find(x => x.id === id)).filter(Boolean).sort(byDate) : D.filter(p => val(p, state.tab) === state.sel).sort(byDate);")

# 4. on each playlist page, its main artists, each one leading to its other playlists
rep("'<a href=\"' + sp(p.id) + '\" style=\"color:#E7A27C;font:700 15px Inter Tight,sans-serif\">Open in Spotify</a></div></div>' +",
    "'<a href=\"' + sp(p.id) + '\" style=\"color:#E7A27C;font:700 15px Inter Tight,sans-serif\">Open in Spotify</a></div></div>' +\n"
    "    ((AR.pl[p.id] || []).length ? '<h2>Artists in this one</h2><div class=\"arts\">' + AR.pl[p.id].map(a => { const n = (AR.map[a] || [p.id]).length; return n > 1 ? '<a href=\"#a-' + encodeURIComponent(a) + '\"><b>' + esc(a) + '</b><span class=\"meta\">also in ' + (n - 1) + (n === 2 ? ' other playlist' : ' other playlists') + '</span></a>' : '<span><b>' + esc(a) + '</b><span class=\"meta\">only here</span></span>'; }).join('') + '</div>' : '') +")

# 5. #a-<artist> opens the home page with that artist picked
rep("  if (h.startsWith('p-')) page(h.slice(2));",
    "  if (h.startsWith('a-')) { state.tab = 'artist'; state.sel = decodeURIComponent(h.slice(2)); state.q = ''; home(); const pk = document.getElementById('picked'); if (pk) setTimeout(() => pk.scrollIntoView({ block: 'start' }), 50); }\n  else if (h.startsWith('p-')) page(h.slice(2));")
rep("D = JSON.parse(document.getElementById('data').textContent); route();",
    "D = JSON.parse(document.getElementById('data').textContent); AR = JSON.parse(document.getElementById('artists').textContent); route();")

# 6. a little style for the artist links
rep("</style>", ".arts{display:flex;flex-wrap:wrap;gap:10px;margin:0 0 8px}.arts>a,.arts>span{display:flex;flex-direction:column;gap:2px;padding:10px 14px;border:1px solid rgba(255,255,255,.18);border-radius:10px;text-decoration:none;color:inherit;font-family:'Inter Tight',sans-serif}.arts>a:hover{border-color:#E7A27C}.arts .meta{font-size:12px}\n</style>")

open(p, 'w', encoding='utf-8').write(h)
print('patched', p)

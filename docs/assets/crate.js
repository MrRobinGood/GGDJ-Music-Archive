/* My crate: what a visitor keeps, saved only in their own browser.
   Shared by every music page. Robin's archive never sees it. */
(function(){
  if (window.Crate) return;
  var KEY = 'ggdj-crate';
  // 0.50: the round button draws its sign, so it sits in the exact centre of the circle
  var ICON_ADD = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" style="display:block"><path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>';
  var ICON_ON = '<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" style="display:block"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  var me = document.currentScript && document.currentScript.src || '';
  var BASE = me ? me.replace(/assets\/crate\.js.*$/, '') : '/music/';   // the /music/ folder
  var PAGE = BASE + 'my-crate/';
  function esc(s){ return String(s == null ? '' : s).replace(/[&<>"']/g, function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]; }); }
  function load(){ try { var a = JSON.parse(localStorage.getItem(KEY) || '[]'); return Array.isArray(a) ? a : []; } catch(e){ return []; } }
  function save(a){ try { localStorage.setItem(KEY, JSON.stringify(a.slice(0, 300))); } catch(e){} paint(); }
  function key(x){ return x.k + ':' + x.id + (x.ts != null ? '@' + x.ts : ''); }
  function abs(u){ try { return u ? new URL(u, location.href).href : ''; } catch(e){ return u || ''; } }

  var C = {
    BASE: BASE, PAGE: PAGE, esc: esc, key: key,
    all: load,
    count: function(){ return load().length; },
    has: function(x){ var k = key(x); return load().some(function(y){ return key(y) === k; }); },
    add: function(x, quiet){ var a = load(), k = key(x); if (a.some(function(y){ return key(y) === k; })) return; x.c = abs(x.c); x.at = Date.now(); a.unshift(x); save(a); if (!quiet) toast(true); },
    remove: function(x){ var k = key(x); save(load().filter(function(y){ return key(y) !== k; })); },
    toggle: function(x){ if (C.has(x)) { C.remove(x); toast(false); return false; } C.add(x); return true; },
    // The round + button (or a pill with words when opt.label is set)
    btn: function(x, opt){
      opt = opt || {};
      var on = C.has(x);
      var cls = 'crate-b' + (opt.label ? ' crate-pill' : '') + (opt.dark ? ' dk' : '') + (opt.small ? ' sm' : '') + (on ? ' on' : '');
      var txt = opt.label ? (on ? '✓ In your crate' : '+ ' + opt.label) : (on ? ICON_ON : ICON_ADD);
      return '<button type="button" class="' + cls + '" data-crate="' + esc(JSON.stringify(x)) + '" data-label="' + esc(opt.label || '') + '" aria-pressed="' + on + '" aria-label="' + (on ? 'Take out of my crate: ' : 'Keep in my crate: ') + esc(x.t) + '" title="' + (on ? 'In your crate. Press to take it out.' : 'Keep in my crate') + '">' + txt + '</button>';
    }
  };
  window.Crate = C;

  // One small note at the bottom after keeping
  var tt = null;
  function toast(kept){
    var el = document.getElementById('crate-toast');
    if (!el) { el = document.createElement('div'); el.id = 'crate-toast'; el.setAttribute('role', 'status'); document.body.appendChild(el); }
    el.innerHTML = kept ? 'Kept in your crate. <a href="' + esc(PAGE) + '">See your crate</a>' : 'Taken out of your crate.';
    el.classList.add('on'); clearTimeout(tt); tt = setTimeout(function(){ el.classList.remove('on'); }, 3200);
  }

  // Keeps every button and the top bar in step with the crate
  function paint(){
    var n = load().length;
    document.querySelectorAll('.crate-b').forEach(function(b){
      var x; try { x = JSON.parse(b.getAttribute('data-crate')); } catch(e){ return; }
      var on = C.has(x), lab = b.getAttribute('data-label');
      b.classList.toggle('on', on); b.setAttribute('aria-pressed', on);
      if (lab) b.textContent = on ? '✓ In your crate' : '+ ' + lab; else b.innerHTML = on ? ICON_ON : ICON_ADD;
      b.setAttribute('aria-label', (on ? 'Take out of my crate: ' : 'Keep in my crate: ') + (x.t || ''));
    });
    document.querySelectorAll('.sitebar nav').forEach(function(nav){
      var a = nav.querySelector('.crate-nav');
      if (!n) { if (a) a.remove(); return; }
      if (!a) { a = document.createElement('a'); a.className = 'crate-nav'; a.href = PAGE; nav.appendChild(a); }
      a.textContent = 'My crate · ' + n;
      if (location.pathname.indexOf('/my-crate/') >= 0) a.setAttribute('aria-current', 'page');
    });
  }
  C.paint = paint;

  document.addEventListener('click', function(e){
    var b = e.target.closest && e.target.closest('.crate-b');
    if (!b) return;
    e.preventDefault(); e.stopPropagation();
    var x; try { x = JSON.parse(b.getAttribute('data-crate')); } catch(err){ return; }
    C.toggle(x);
  }, true);

  // Pages redraw themselves: repaint after each redraw
  var pend = false;
  new MutationObserver(function(){ if (pend) return; pend = true; requestAnimationFrame(function(){ pend = false; paint(); }); })
    .observe(document.documentElement, { childList: true, subtree: true });
  window.addEventListener('storage', function(e){ if (e.key === KEY) paint(); });

  var css = document.createElement('style');
  css.textContent =
    '.crate-b{position:relative;z-index:3;flex:none;width:40px;height:40px;border-radius:50%;border:1px solid #DDD5C8;background:#fff;color:#1D1B18;font:700 18px/1 "Inter Tight",sans-serif;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;padding:0}' +
    '.crate-b:hover{border-color:#A8481F;color:#A8481F}' +
    '.crate-b.on{background:#1D1B18;border-color:#1D1B18;color:#fff}' +
    '.crate-b.dk{background:transparent;border-color:#7A6C5F;color:#F3EEE6}.crate-b.dk:hover{border-color:#E7A27C;color:#E7A27C}.crate-b.dk.on{background:#F3EEE6;border-color:#F3EEE6;color:#1D1B18}' +
    '.crate-b.sm{width:34px;height:34px;font-size:16px}' +
    '.crate-b.crate-pill{width:auto;height:auto;min-height:40px;border-radius:20px;padding:0 16px;font-size:14px}' +
    '.crate-b:focus-visible{outline:2px solid #A8481F;outline-offset:2px}' +
    '.crate-nav{font-weight:700!important;color:#A8481F!important}' +
    '#crate-toast{position:fixed;left:50%;bottom:24px;transform:translate(-50%,20px);opacity:0;pointer-events:none;z-index:40;background:#1D1B18;color:#fff;font:500 15px "Inter Tight",sans-serif;padding:12px 18px;border-radius:10px;box-shadow:0 8px 24px rgba(0,0,0,.25);transition:.2s;max-width:calc(100vw - 32px)}' +
    '#crate-toast.on{opacity:1;transform:translate(-50%,0);pointer-events:auto}#crate-toast a{color:#E7A27C;margin-left:8px}' +
    'body.mini-on #crate-toast{bottom:100px}';
  document.head.appendChild(css);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', paint); else paint();
})();

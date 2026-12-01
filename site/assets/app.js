// ----- mobile docs panel -----
const docsPanel = document.querySelector('.docs-panel');
const menuBtn = document.querySelector('.mobile-menu');
menuBtn?.addEventListener('click', () => docsPanel?.classList.toggle('open'));
document.addEventListener('click', e => {
  if (innerWidth < 780 && docsPanel?.classList.contains('open') &&
      !docsPanel.contains(e.target) && e.target !== menuBtn) docsPanel.classList.remove('open');
});

// ----- theme (persisted) -----
const THEME_KEY = 'shshaz22-theme';
try { if (localStorage.getItem(THEME_KEY) === 'contrast') document.body.classList.add('contrast'); } catch {}
document.querySelector('[data-theme]')?.addEventListener('click', () => {
  document.body.classList.toggle('contrast');
  try { localStorage.setItem(THEME_KEY, document.body.classList.contains('contrast') ? 'contrast' : 'light'); } catch {}
});

// ----- print / copy link -----
document.querySelector('[data-print]')?.addEventListener('click', () => window.print());
document.querySelector('[data-copy]')?.addEventListener('click', async e => {
  try { await navigator.clipboard.writeText(location.href);
    e.currentTarget.textContent = 'הקישור הועתק';
    setTimeout(() => e.currentTarget.textContent = 'העתקת קישור', 1500); } catch {}
});

// ----- full-text search across all documents -----
const searchDialog = document.querySelector('.search-dialog');
const searchInput = document.querySelector('#global-search');
const resultsBox = document.querySelector('.search-results');
document.querySelectorAll('[data-search]').forEach(b => b.addEventListener('click', () => {
  searchDialog?.classList.add('open'); setTimeout(() => searchInput?.focus(), 20);
}));
searchDialog?.addEventListener('click', e => { if (e.target === searchDialog) searchDialog.classList.remove('open'); });
document.addEventListener('keydown', e => { if (e.key === 'Escape') searchDialog?.classList.remove('open'); });

let INDEX = null;
async function loadIndex() {
  if (INDEX) return INDEX;
  // The index is a plain script (window.SEARCH_INDEX), loaded on first search. A <script> tag
  // works when the site is opened straight from disk (file://), where fetch() is blocked.
  if (!window.SEARCH_INDEX) {
    await new Promise(done => {
      const tag = document.createElement('script');
      tag.src = 'search-index.js';
      tag.onload = tag.onerror = done;
      document.head.appendChild(tag);
    });
  }
  INDEX = window.SEARCH_INDEX || [];
  return INDEX;
}
const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
function snippet(text, q) {
  const i = text.toLowerCase().indexOf(q.toLowerCase());
  if (i < 0) return text.slice(0, 150);
  const s = Math.max(0, i - 55), e = Math.min(text.length, i + q.length + 90);
  return (s ? '…' : '') + text.slice(s, e) + (e < text.length ? '…' : '');
}
function hl(text, q) {
  return text.replace(new RegExp(esc(q), 'gi'), m => `<mark>${m}</mark>`);
}
async function runSearch() {
  const q = searchInput.value.trim();
  if (!resultsBox) return;
  if (q.length < 2) { resultsBox.innerHTML = ''; return; }
  const idx = await loadIndex();
  const ql = q.toLowerCase();
  const hits = [];
  for (const doc of idx) {
    for (const sec of doc.sections) {
      const inHead = sec.heading.toLowerCase().includes(ql);
      const inText = sec.text.toLowerCase().includes(ql);
      if (inHead || inText) {
        hits.push({ slug: doc.slug, title: doc.title, id: sec.id, heading: sec.heading,
                    snip: inText ? snippet(sec.text, q) : sec.text.slice(0, 150),
                    score: inHead ? 0 : 1 });
      }
    }
  }
  hits.sort((a, b) => a.score - b.score);
  if (!hits.length) { resultsBox.innerHTML = '<div style="padding:11px;color:#8492a6">לא נמצאו תוצאות</div>'; return; }
  resultsBox.innerHTML = hits.slice(0, 30).map(h =>
    `<a href="${h.slug}.html#${h.id}">
       <div class="sr-doc">SHSHAZ22 — ${h.title}</div>
       <div class="sr-head">${hl(h.heading, q)}</div>
       <div class="sr-snip">${hl(h.snip, q)}</div>
     </a>`).join('');
}
searchInput?.addEventListener('input', runSearch);

// ----- TOC scroll-spy -----
const tocLinks = [...document.querySelectorAll('.toc-list a')];
if (tocLinks.length) {
  const observer = new IntersectionObserver(entries => {
    entries.filter(x => x.isIntersecting).forEach(x => {
      tocLinks.forEach(a => a.classList.toggle('current', a.getAttribute('href') === '#' + x.target.id));
    });
  }, { rootMargin: '-18% 0px -72% 0px' });
  document.querySelectorAll('.article h2[id],.article h3[id]').forEach(h => observer.observe(h));
}

// ----- in-page anchor scrolling (fix: land below fixed header, ignore overflow-container quirks) -----
(function () {
  const headerH = parseInt(getComputedStyle(document.documentElement).getPropertyValue('--header-h')) || 70;
  const OFFSET = headerH + 20;
  document.addEventListener('click', function (e) {
    const a = e.target.closest('a[href^="#"]');
    if (!a) return;
    const id = decodeURIComponent(a.getAttribute('href').slice(1));
    if (!id) return;
    const el = document.getElementById(id);
    if (!el) return;
    e.preventDefault();
    const y = el.getBoundingClientRect().top + window.scrollY - OFFSET;
    window.scrollTo({ top: y, behavior: 'smooth' });
    history.replaceState(null, '', '#' + id);
  });
})();

// ----- keep the מסמכים (documents) panel from resetting to top on navigation -----
(function () {
  const panel = document.querySelector('.docs-panel');
  if (!panel) return;
  const KEY = 'shshaz22-docsScroll';
  // save scroll position just before leaving (click on any doc link, or unload)
  const save = () => { try { sessionStorage.setItem(KEY, panel.scrollTop); } catch (e) {} };
  panel.addEventListener('click', e => { if (e.target.closest('a')) save(); });
  window.addEventListener('pagehide', save);
  window.addEventListener('beforeunload', save);
  // restore on load
  let restored = false;
  try {
    const v = sessionStorage.getItem(KEY);
    if (v !== null) { panel.scrollTop = parseInt(v, 10) || 0; restored = true; }
  } catch (e) {}
  // make sure the current document is visible (covers arriving via search / pager / first visit)
  const active = panel.querySelector('.doc-link.active');
  if (active) {
    const r = active.getBoundingClientRect(), pr = panel.getBoundingClientRect();
    if (!restored || r.top < pr.top || r.bottom > pr.bottom) {
      active.scrollIntoView({ block: 'center' });
    }
  }
})();

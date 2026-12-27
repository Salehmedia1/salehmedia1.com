// كاميرا صالح في الرئيسية: 4 صور تتحرك بالدور، وتوقف باللمس أو بالزر
(() => {
  const box = document.querySelector('.camera .photos'), btn = document.querySelector('.camera button');
  if (!box) return;
  const n = box.children.length, reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;
  [...box.children].slice(0, 2).forEach(a => {
    const c = a.cloneNode(true); c.tabIndex = -1; c.setAttribute('aria-hidden', 'true'); box.append(c);
  });
  const gap = i => box.children[i].getBoundingClientRect().right - box.getBoundingClientRect().right;
  const go = (i, how) => box.scrollBy({ left: gap(i), behavior: how });
  const now = () => [...box.children].reduce((m, _, i) => Math.abs(gap(i)) < Math.abs(gap(m)) ? i : m, 0);
  let off = reduce, hold = false, seen = false;
  const label = () => { btn.textContent = off ? '▶' : '❚❚'; btn.setAttribute('aria-label', off ? 'تشغيل حركة الصور' : 'إيقاف حركة الصور'); };
  btn.hidden = false; label();
  btn.onclick = () => { off = !off; label(); };
  box.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') hold = true; });
  box.addEventListener('pointerleave', () => { hold = false; });
  let t; box.addEventListener('touchstart', () => { hold = true; clearTimeout(t); t = setTimeout(() => { hold = false; }, 6000); }, { passive: true });
  new IntersectionObserver(([e]) => {
    seen = e.isIntersecting;
    if (seen) box.querySelectorAll('img').forEach(i => { i.loading = 'eager'; });
  }, { threshold: .3 }).observe(box);
  setInterval(() => {
    if (off || hold || !seen || document.hidden) return;
    let i = now();
    if (i >= n) { i -= n; go(i, 'instant'); }
    go(i + 1, 'smooth');
  }, 3200);
})();

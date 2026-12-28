// في الرئيسية: الإطار الأصفر المخفي يظهر على صور كل قسم بالدور، ويوقف بالزر
document.querySelectorAll('.camera').forEach(sec => {
  const box = sec.querySelector('.photos'), btn = sec.querySelector('button');
  const pics = [...box.children];
  let i = -1, seen = false, off = matchMedia('(prefers-reduced-motion:reduce)').matches;
  const show = k => pics.forEach((a, j) => a.classList.toggle('on', j === k));
  const label = () => { btn.textContent = off ? '▶' : '❚❚'; btn.setAttribute('aria-label', off ? 'تشغيل حركة الصور' : 'إيقاف حركة الصور'); };
  btn.hidden = false; label();
  btn.onclick = () => { off = !off; if (off) show(-1); sec.classList.toggle('off', off); label(); };
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; }, { threshold: .3 }).observe(box);
  setInterval(() => { if (!off && seen && !document.hidden) show(i = (i + 1) % pics.length); }, 1800);
});

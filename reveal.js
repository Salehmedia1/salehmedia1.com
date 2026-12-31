// أول الشاشة ثابت كما هو، وما تحته يظهر واحدًا واحدًا كلما نزل القارئ
// الرئيسية حركتها في moves.js
if (!window.Motion && !matchMedia('(prefers-reduced-motion: reduce)').matches && 'IntersectionObserver' in window) {
  const parts = [...document.querySelectorAll('main h2, .card, .columns article, .list article, main .btn, .tv, .radio, .mine li, .wall a, .jobs>li, .columns .lines li')]
    .filter(el => el.getBoundingClientRect().top > innerHeight * .92);
  const show = list => list.forEach((el, i) => { el.style.setProperty('--i', Math.min(i, 5)); el.classList.add('in'); eye.unobserve(el); });
  const eye = new IntersectionObserver(seen => show(seen.filter(e => e.isIntersecting).map(e => e.target)), { rootMargin: '0px 0px -7% 0px' });
  parts.forEach(el => {
    if (el.tagName === 'H2' && parseFloat(getComputedStyle(el).borderBottomWidth)) el.classList.add('line');
    el.classList.add('rv');
    eye.observe(el);
  });
  // نهاية الصفحة، والوصول بلوحة المفاتيح، والطباعة: لا يبقى شيء مخفيًا
  const rest = () => show(parts.filter(el => !el.classList.contains('in')));
  addEventListener('scroll', () => { if (innerHeight + scrollY >= document.documentElement.scrollHeight - 4) rest(); }, { passive: true });
  addEventListener('beforeprint', rest);
  document.addEventListener('focusin', e => { const el = e.target.closest('.rv'); if (el) show([el]); });
}
// زر السيرة: يحفظ الملف مباشرة بدل عرضه في المتصفح، ثم علامة صح. المتصفحات داخل التطبيقات يبقى لها الرابط العادي
document.querySelector('.cv[href]')?.addEventListener('click', async e => {
  const b = e.currentTarget, done = () => { b.classList.add('done'); setTimeout(() => b.classList.remove('done'), 2600); };
  const inApp = /iPhone|iPad/.test(navigator.userAgent) && !/Safari\//.test(navigator.userAgent) || /; wv\)/.test(navigator.userAgent);
  if (inApp || !window.fetch) return done();
  e.preventDefault();
  try {
    const r = await fetch(b.href);
    if (!r.ok) throw 0;
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([await r.arrayBuffer()], { type: 'application/octet-stream' }));
    a.download = b.download;
    document.body.append(a); a.click(); a.remove();
    setTimeout(() => URL.revokeObjectURL(a.href), 60000);
    done();
  } catch { location.href = b.href; }
});
// قائمة الأقسام: بعد تجاوز الهيدر تثبت أعلى الشاشة مصغّرة، ومكان الهيدر يبقى محجوزًا حتى لا تقفز الصفحة
{
  const head = document.querySelector('header'), sheet = head.parentElement;
  let tall = head.offsetHeight;
  const check = () => {
    const on = scrollY > tall - 34;
    if (on === head.classList.contains('mini')) return;
    if (on) tall = head.offsetHeight;
    sheet.style.paddingTop = on ? tall + 'px' : '';
    head.classList.toggle('mini', on);
  };
  addEventListener('scroll', check, { passive: true });
  addEventListener('resize', () => { head.classList.remove('mini'); sheet.style.paddingTop = ''; tall = head.offsetHeight; check(); });
  check();
}

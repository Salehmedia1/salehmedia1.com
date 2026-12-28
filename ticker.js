// شريط الأخبار: عناوين سبق مع رابط كل خبر ومصدره، وفق شروط sabq.org/rss. يختفي إن تعذر الجلب
{
  const bar = document.querySelector('.ticker'), list = bar.querySelector('ul'), stop = bar.querySelector('button');
  const run = () => {
    const copy = list.cloneNode(true);
    copy.setAttribute('aria-hidden', 'true');
    copy.querySelectorAll('a').forEach(a => a.tabIndex = -1);
    list.after(copy);
    bar.style.setProperty('--time', Math.max(20, list.scrollWidth / 55) + 's');
    bar.classList.add('go');
  };
  stop.addEventListener('click', () => {
    const paused = bar.classList.toggle('paused');
    stop.setAttribute('aria-label', paused ? 'تشغيل الشريط' : 'إيقاف الشريط');
    stop.textContent = paused ? '▶' : '❚❚';
  });
  const load = u => fetch(u, { signal: AbortSignal.timeout(6000) }).then(r => r.ok ? r.json() : Promise.reject());
  load('https://raw.githubusercontent.com/Salehmedia1/salehmedia1.com/news/news.json').catch(() => load('news.json')).then(d => {
    const items = d.items.filter(i => i.t && /^https:\/\/(www\.alarabiya\.net|sabq\.org)\//.test(i.u)).map(i => {
      const li = document.createElement('li'), a = document.createElement('a'), s = document.createElement('small');
      a.href = i.u; a.textContent = i.t; a.target = '_blank'; a.rel = 'noopener';
      s.textContent = 'المصدر: ' + d.source;
      a.append(s); li.append(a); return li;
    });
    if (!items.length) return;
    list.replaceChildren(...items);
    bar.hidden = false;
    document.fonts.ready.then(run);
  }).catch(() => {});
}

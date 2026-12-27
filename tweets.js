// آخر التغريدات عبر أداة إكس الرسمية. إكس لا يعرضها لغير المسجلين فيه، وعندها تبقى التغريدات المكتوبة في الصفحة
{
  const box = document.querySelector('.feed'), note = document.querySelector('.mine');
  const load = () => {
    const s = document.createElement('script');
    s.src = 'https://platform.twitter.com/widgets.js';
    s.async = true;
    s.onload = () => window.twttr?.ready(t => {
      box.hidden = false;
      box.classList.add('wait');
      t.widgets.createTimeline({ sourceType: 'profile', screenName: 'Salehmedia1' }, box,
        { height: 460, lang: 'ar', dnt: true, chrome: 'noheader nofooter transparent' })
        .then(el => setTimeout(() => {
          const ok = el && el.getBoundingClientRect().height > 150;
          box.classList.remove('wait');
          box.hidden = !ok;
          note.hidden = ok;
        }, 2500)).catch(() => { box.hidden = true; });
    });
    document.head.append(s);
  };
  const eye = new IntersectionObserver(e => { if (e[0].isIntersecting) { eye.disconnect(); load(); } }, { rootMargin: '400px' });
  eye.observe(document.querySelector('.tweets'));
}

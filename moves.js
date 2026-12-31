// حركات هادئة للرئيسية بمكتبة Motion. إذا تعذّر تحميلها أو كان الجهاز على «تقليل الحركة» تبقى الصفحة ظاهرة كما هي
if (window.Motion && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const { animate, inView, scroll, stagger, hover, press } = Motion;
  const $$ = s => [...document.querySelectorAll(s)];
  const ease = [.22, 1, .36, 1];
  const hide = (list, y) => list.forEach(el => { el.style.opacity = 0; el.style.transform = `translateY(${y}px)`; });
  const rise = (list, y, gap = .09, wait = 0) => animate(list, { opacity: [0, 1], y: [y, 0] }, { duration: .8, ease, delay: stagger(gap, { startDelay: wait }) });
  document.documentElement.classList.add('moves');

  // خط أصفر أعلى الشاشة يبيّن موضع القراءة
  const bar = document.createElement('div');
  bar.id = 'bar'; bar.setAttribute('aria-hidden', 'true'); document.body.append(bar);
  scroll(animate(bar, { scaleX: [0, 1] }, { ease: 'linear' }));

  // خط أصفر تحت عناوين الأقسام
  $$('main>section h2').forEach(h => { const line = document.createElement('span'); line.className = 'ul'; h.append(line); });

  const hero = $$('.who h1, .who .say, .who .social, .who .next'), face = $$('.face');
  hide(hero, 22); hide(face, 34);
  rise(hero, 22, .12, .1); rise(face, 34, 0, .25);

  $$('main h2').filter(h => !h.closest('aside')).forEach(h => {
    const line = h.querySelector('.ul');
    hide([h], 16); if (line) line.style.transform = 'scaleX(0)';
    inView(h, () => { rise([h], 16); if (line) animate(line, { scaleX: [0, 1] }, { duration: 1, ease, delay: .2 }); }, { amount: .2 });
  });
  // كل عنصر يظهر عند وصوله للشاشة، والمتجاوران يتتابعان
  $$('.cards, .photos, aside').forEach(box => {
    const items = box.matches('aside') ? [...box.querySelectorAll('h2, .tv, .mine li')] : [...box.children];
    hide(items, 26);
    items.forEach((el, i) => inView(el, () => { rise([el], 26, 0, i % 2 * .1); }, { amount: .1 }));
  });

  hover('.card', el => {
    animate(el, { boxShadow: '0 10px 24px rgba(0,0,0,.13)' }, { duration: .25 });
    return () => animate(el, { boxShadow: '0 0 0 rgba(0,0,0,0)' }, { duration: .25 });
  });
  press('.card, .photos a, .btn', el => {
    animate(el, { scale: .975 }, { duration: .12 });
    return () => animate(el, { scale: 1 }, { type: 'spring', stiffness: 420, damping: 22 });
  });
}

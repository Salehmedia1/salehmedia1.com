// قصاصات وأيقونات صحفية تتساقط عند أول فتح للموقع. مرة لكل زيارة، ولا تمنع القراءة أو الضغط.
{
  let seen = false;
  try { seen = sessionStorage.getItem('intro'); sessionStorage.setItem('intro', '1'); } catch {}
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!seen && !calm) {
    const icon = {
      pen: '<path d="M4 20l1-5L16 4l4 4L9 19z"/><path d="M13.5 6.5l4 4"/>',
      mic: '<rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5.5 11a6.5 6.5 0 0 0 13 0M12 17.5V21M8.5 21h7"/>',
      camera: '<path d="M3 8h4l2-3h6l2 3h4v11H3z"/><circle cx="12" cy="13" r="3.6"/>',
      paper: '<path d="M4 5h13v14H6a2 2 0 0 1-2-2zM17 9h3v8a2 2 0 0 1-2 2"/><path d="M7 8.5h7M7 12h7M7 15h4"/>',
      quote: '<path d="M10 7H5v6h5zM10 13c0 2.5-1.5 4-4 4.5M19 7h-5v6h5zM19 13c0 2.5-1.5 4-4 4.5"/>'
    };
    const torn = ['3% 0,97% 4%,100% 52%,95% 98%,48% 95%,2% 100%,5% 47%', '0 5%,52% 0,100% 3%,96% 50%,99% 96%,45% 100%,3% 95%', '4% 3%,60% 0,96% 5%,100% 97%,55% 94%,0 98%,3% 55%'];
    const photo = [['extra', '30% 0'], ['carwash', '20% 20%'], ['aramco', '40% 30%'], ['extra', '0 100%'], ['carwash', '100% 0'], ['aramco', '50% 0']];
    const small = innerWidth < 700, count = small ? 16 : 28;
    const stage = document.createElement('div');
    stage.className = 'intro';
    stage.setAttribute('aria-hidden', 'true');
    document.body.append(stage);
    const names = Object.keys(icon), ends = [];
    for (let i = 0; i < count; i++) {
      const el = document.createElement('div');
      const isIcon = i % 5 < 2;
      const near = .7 + (i * 7 % 10) / 16;               // حجم أكبر = أقرب للعين وأسرع
      el.className = isIcon ? 'bit icon' : 'bit clip';
      if (isIcon) {
        el.innerHTML = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">' + icon[names[(Math.floor(i / 5) * 2 + i % 5) % names.length]] + '</svg>';
      } else {
        const [src, pos] = photo[i % photo.length];
        el.innerHTML = '<i style="background-image:url(img/' + src + '.jpg);background-position:' + pos + ';clip-path:polygon(' + torn[i % 3] + ')"></i>';
      }
      el.style.width = (isIcon ? 52 : 168) * near * (small ? .72 : 1) + 'px';
      el.style.left = (i * 61.8 + 6) % 100 + '%';
      el.style.zIndex = Math.round(near * 10);
      stage.append(el);
      const turn = (i % 2 ? 1 : -1) * (18 + i * 13 % 50), sway = (i % 3 - 1) * 60;
      ends.push(el.animate([
        { transform: 'translate(-50%,-260px) rotate(' + -turn + 'deg)' },
        { transform: 'translate(calc(-50% + ' + sway + 'px),45vh) rotate(' + turn * .5 + 'deg)', offset: .5 },
        { transform: 'translate(calc(-50% - ' + sway * .5 + 'px),calc(100vh + 260px)) rotate(' + turn * 1.6 + 'deg)' }
      ], { duration: 2900 - near * 700, delay: i * 53 % 1300, easing: 'cubic-bezier(.35,.1,.6,.95)', fill: 'both' }).finished);
    }
    Promise.allSettled(ends).then(() => stage.remove());
  }
}

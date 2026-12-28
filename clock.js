// اليوم والتاريخ الميلادي والهجري (تقويم أم القرى) والوقت، بتوقيت الرياض، ويتحدث تلقائيًا
{
  const bar = document.querySelector('.now'), [day, greg, hijri, time] = bar.querySelectorAll('b, span, time');
  const f = (cal, o) => new Intl.DateTimeFormat(`ar-SA-u-ca-${cal}-nu-latn`, { timeZone: 'Asia/Riyadh', ...o });
  const D = { day: 'numeric', month: 'long', year: 'numeric' };
  const parts = (fmt, d) => { const p = Object.fromEntries(fmt.formatToParts(d).map(x => [x.type, x.value])); return `${p.day} ${p.month} ${p.year}`; };
  const fd = f('gregory', { weekday: 'long' }), fg = f('gregory', D), fh = f('islamic-umalqura', D), ft = f('gregory', { hour: 'numeric', minute: '2-digit', hour12: true });
  const tick = () => {
    const d = new Date();
    day.textContent = fd.format(d); greg.textContent = parts(fg, d) + ' م'; hijri.textContent = parts(fh, d) + ' هـ'; time.textContent = ft.format(d);
    setTimeout(tick, 60050 - d % 60000);
  };
  tick(); bar.hidden = false;
  document.addEventListener('visibilitychange', () => { if (!document.hidden) { const d = new Date(); time.textContent = ft.format(d); } });
}

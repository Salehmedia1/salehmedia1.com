// ينسخ رابط المقال، ويظهر «تم نسخ الرابط» لثانيتين
document.querySelectorAll('.share button').forEach(b => {
  const label = b.parentElement.querySelector('span'), was = label.textContent;
  let timer;
  b.addEventListener('click', async () => {
    let ok = true;
    try { await navigator.clipboard.writeText(b.dataset.url); }
    catch {
      const t = document.createElement('textarea');
      t.value = b.dataset.url;
      t.style.cssText = 'position:fixed;opacity:0';
      document.body.append(t);
      t.select();
      ok = document.execCommand('copy');
      t.remove();
    }
    label.textContent = ok ? 'تم نسخ الرابط' : 'تعذر النسخ';
    b.classList.toggle('done', ok);
    clearTimeout(timer);
    timer = setTimeout(() => { label.textContent = was; b.classList.remove('done'); }, 2000);
  });
});

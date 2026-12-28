// يفتح بث القناة في مكانه، ويوقف أي بث ثانٍ
{
  const stopTv = () => document.querySelectorAll('.tv iframe').forEach(f => {
    f.previousElementSibling.setAttribute('aria-expanded', 'false');
    f.remove();
  });
  document.querySelectorAll('.tv button').forEach(b => {
    b.setAttribute('aria-expanded', 'false');
    b.addEventListener('click', () => {
      const open = b.getAttribute('aria-expanded') === 'true';
      stopTv();
      if (open) return;
      const f = document.createElement('iframe');
      f.src = 'https://www.youtube.com/embed/live_stream?autoplay=1&channel=' + b.dataset.ch;
      f.title = 'بث مباشر: ' + b.textContent.trim();
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      f.allowFullscreen = true;
      f.referrerPolicy = 'strict-origin-when-cross-origin';
      b.parentElement.append(f);
      b.setAttribute('aria-expanded', 'true');
    });
  });
  document.querySelector('.radio a').addEventListener('click', stopTv);
}

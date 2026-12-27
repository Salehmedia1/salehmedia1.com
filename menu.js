// القائمة المنسدلة: تنزل اللوحة ثم تسقط الصفحات واحدة واحدة
{
  const button = document.querySelector('.menu'), menu = document.getElementById('menu'), root = document.documentElement;
  root.classList.add('js');
  const set = open => {
    root.classList.toggle('open', open);
    button.setAttribute('aria-expanded', open);
    button.firstElementChild.textContent = open ? 'إغلاق' : 'القائمة';
  };
  button.addEventListener('click', () => set(!root.classList.contains('open')));
  addEventListener('keydown', e => { if (e.key === 'Escape' && root.classList.contains('open')) { set(false); button.focus(); } });
  document.addEventListener('click', e => { if (!e.target.closest('header')) set(false); });
  addEventListener('pageshow', () => set(false));
}

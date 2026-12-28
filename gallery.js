// معرض الصور: تفتح الصورة داخل الصفحة مع تكبير وتنقل بالإصبع (مكتبة PhotoSwipe)
import PhotoSwipeLightbox from './photoswipe/photoswipe-lightbox.esm.min.js';
const fit = z => Math.min(z.panAreaSize.x / z.elementSize.x, z.panAreaSize.y / z.elementSize.y, 2);
const box = new PhotoSwipeLightbox({
  gallery: '.photos', children: 'a', pswpModule: () => import('./photoswipe/photoswipe.esm.min.js'),
  showHideAnimationType: 'fade', bgOpacity: 1, indexIndicatorSep: ' من ',
  initialZoomLevel: fit, secondaryZoomLevel: z => fit(z) * 2, maxZoomLevel: z => fit(z) * 4,
  closeTitle: 'إغلاق', zoomTitle: 'تكبير', arrowPrevTitle: 'السابق', arrowNextTitle: 'التالي', errorMsg: 'تعذر فتح الصورة'
});
box.addFilter('domItemData', (d, el, a) => {
  const i = a.querySelector('img');
  return { ...d, src: a.href, w: +i.getAttribute('width'), h: +i.getAttribute('height'), alt: i.alt };
});
box.init();

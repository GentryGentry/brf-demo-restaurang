// Delade hjälpfunktioner för Restaurang Solkällan
export function watchMobile(callback, breakpoint) {
  breakpoint = breakpoint || 860;
  var mq = window.matchMedia('(max-width: ' + breakpoint + 'px)');
  var handler = function () { callback(mq.matches); };
  handler();
  mq.addEventListener('change', handler);
  return function () { mq.removeEventListener('change', handler); };
}

export function validateEmail(v) {
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v || '');
}

export function validatePhone(v) {
  return /^[0-9+()\s-]{6,20}$/.test(v || '');
}

export function todayISO() {
  var d = new Date();
  var m = String(d.getMonth() + 1).padStart(2, '0');
  var day = String(d.getDate()).padStart(2, '0');
  return d.getFullYear() + '-' + m + '-' + day;
}

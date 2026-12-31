// Demogatans Kebab: bygg din egen och öppet just nu. Beställningen är demo, inget skickas eller sparas.
(() => {
  const form = document.getElementById('bestall'), el = (id) => document.getElementById(id);
  const och = (l) => (l.length > 1 ? l.slice(0, -1).join(', ') + ' och ' + l.at(-1) : l[0] || '');
  const valda = (n) => [...form.querySelectorAll(`[name="${n}"]:checked`)];
  function rakna() {
    const sas = valda('sas').map((x) => x.value), extra = valda('extra').map((x) => x.value), med = [...sas, ...extra];
    el('mening').textContent = `${valda('fyllning')[0].value} ${valda('i')[0].value} ${med.length ? 'med ' + och(med) : 'utan sås'}`;
    el('summa').value = [...form.querySelectorAll(':checked')].reduce((s, x) => s + +x.dataset.pris, 0);
  }
  form.addEventListener('change', () => { el('svar').textContent = ''; rakna(); });
  form.addEventListener('submit', (e) => { e.preventDefault(); el('svar').textContent = 'Så här smidigt kan det vara. Det här är en demo, så ingen beställning har skickats.'; });
  rakna();
  // Öppet nu, i svensk tid. Natten mot lördag och söndag är det öppet till 03.
  const d = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Stockholm', weekday: 'short', hour: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).map((p) => [p.type, p.value]));
  const h = +d.hour, helg = d.weekday === 'Fri' || d.weekday === 'Sat', natt = (d.weekday === 'Sat' || d.weekday === 'Sun') && h < 3;
  document.querySelector('.lage').textContent = natt || (helg && h >= 11) ? 'Öppet nu, till 03' : h >= 11 && h < 23 ? 'Öppet nu, till 23' : 'Stängt nu, öppnar 11';
})();

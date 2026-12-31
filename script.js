// Solkällan: meny, årstider, bordsbokning och kontakt. Bokning och kontakt är demo, inget skickas eller sparas.
(() => {
  const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const knapp = $('.menyknapp'), topp = $('.topp'), film = $('.film');
  const satt = (oppen) => { document.body.classList.toggle('oppen', oppen); knapp.setAttribute('aria-expanded', oppen); knapp.textContent = oppen ? 'Stäng' : 'Meny'; };
  knapp.addEventListener('click', () => satt(!document.body.classList.contains('oppen')));
  addEventListener('keydown', (e) => { if (e.key === 'Escape' && document.body.classList.contains('oppen')) { satt(false); knapp.focus(); } });
  if (film) { const f = () => topp.classList.toggle('fast', film.getBoundingClientRect().bottom < innerHeight - 24); addEventListener('scroll', f, { passive: true }); f(); }
  else { const f = () => { topp.style.top = `-${$('.demo-rad').offsetHeight}px`; }; addEventListener('resize', f, { passive: true }); f(); document.fonts?.ready.then(f); }

  // Årstider på menyn. Sidan öppnar med den årstid som är nu.
  const val = $$('[data-valj]');
  const visa = (k) => { val.forEach((b) => b.setAttribute('aria-pressed', b.dataset.valj === k)); $$('[data-arstid]').forEach((l) => { l.hidden = l.dataset.arstid !== k; }); };
  if ($('[data-arstid]')) { val.forEach((b) => b.addEventListener('click', () => visa(b.dataset.valj))); visa(['vinter', 'vinter', 'var', 'var', 'var', 'sommar', 'sommar', 'sommar', 'host', 'host', 'host', 'vinter'][new Date().getMonth()]); }

  // Fält
  const KOLL = {
    namn: (v) => v.trim().length < 2 && 'Skriv ditt namn.',
    epost: (v) => !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v.trim()) && 'E-postadressen ser inte rätt ut. Exempel: namn@exempel.se',
    telefon: (v) => !/^[0-9+()\s-]{6,20}$/.test(v.trim()) && 'Skriv ett telefonnummer vi kan nå dig på.',
    text: (v) => v.trim().length < 5 && 'Skriv ditt meddelande.',
  };
  const kolla = (el) => { const f = KOLL[el.name]?.(el.value) || ''; $('#' + el.id + '-fel').textContent = f; el.setAttribute('aria-invalid', !!f); return !f; };
  const falt = (form) => $$('.falt input, .falt textarea', form);
  $$('form').forEach((form) => falt(form).forEach((el) => el.addEventListener('input', () => { if (el.getAttribute('aria-invalid') === 'true') kolla(el); })));
  const giltig = (form) => { const fel = falt(form).filter((el) => !kolla(el)); fel[0]?.focus(); return !fel.length; };
  $('#fraga')?.addEventListener('submit', (e) => { e.preventDefault(); const ok = giltig(e.target); $('.klart', e.target).hidden = !ok; if (ok) e.target.reset(); });

  // Bordsbokning
  const bok = $('#bokning'); if (!bok) return;
  const dag = new Intl.DateTimeFormat('sv-SE', { weekday: 'short', day: 'numeric', month: 'short' }), lang = new Intl.DateTimeFormat('sv-SE', { weekday: 'long', day: 'numeric', month: 'long' });
  const dagar = []; for (let i = 1; dagar.length < 10; i++) { const n = new Date(), d = new Date(n.getFullYear(), n.getMonth(), n.getDate() + i); if (d.getDay() > 1) dagar.push(d); }
  $('#dagar').append(...dagar.map((d, i) => { const l = document.createElement('label'), r = document.createElement('input'), s = document.createElement('span'); r.type = 'radio'; r.name = 'dag'; r.value = i; r.checked = !i; s.textContent = dag.format(d).replaceAll('.', ''); l.append(r, s); return l; }));
  const bord = $$('.bord'), besked = $('#besked'); let valt = null;
  const las = (n) => bok.elements[n].value;
  function rita() {
    const g = +las('gaster'), d = dagar[+las('dag')], t = ['18.00', '18.30', '19.00', '19.30', '20.00'].indexOf(las('tid')); let lediga = 0;
    bord.forEach((b) => {
      const n = +b.dataset.bord, p = +b.dataset.platser, upptaget = (n * 5 + d.getDate() * 3 + t * 2) % 4 === 0, liten = p < g;
      b.disabled = upptaget || liten; if (!b.disabled) lediga++;
      b.setAttribute('aria-label', `Bord ${n}, ${p} platser${upptaget ? ', upptaget' : liten ? ', för litet' : ''}`);
      if (b.disabled && valt === b) valt = null;
    });
    bord.forEach((b) => b.setAttribute('aria-pressed', b === valt));
    $('button[type=submit]', bok).textContent = valt ? `Boka bord ${valt.dataset.bord} kl. ${las('tid')}` : 'Boka';
    besked.textContent = valt ? `Bord ${valt.dataset.bord} för ${g} ${g > 1 ? 'gäster' : 'gäst'}, ${lang.format(d)} kl. ${las('tid')}.` : lediga ? `${lediga} ${lediga > 1 ? 'bord är lediga' : 'bord är ledigt'} då. Välj ett på ritningen.` : 'Alla bord som räcker till är upptagna då. Prova en annan tid eller kväll.';
  }
  bord.forEach((b) => b.addEventListener('click', () => { valt = valt === b ? null : b; $('.klart', bok).hidden = true; rita(); }));
  $$('input[type=radio]', bok).forEach((r) => r.addEventListener('change', rita)); rita();
  bok.addEventListener('submit', (e) => {
    e.preventDefault(); const k = $('.klart', bok); k.hidden = true;
    if (!valt) { besked.textContent = 'Välj ett ledigt bord på ritningen först.'; (bord.find((b) => !b.disabled) || $('input[name=dag]', bok)).focus(); return; }
    if (!giltig(bok)) return;
    k.textContent = `Tack ${las('namn').trim()}. ${besked.textContent} Det här är en demo, så inget bord är bokat och inget har skickats.`; k.hidden = false;
  });
})();

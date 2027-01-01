// Solkällan: meny, årstider, solnedgång, bokning och kontakt. Bokning och kontakt är demo, inget skickas eller sparas.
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

  // Datum räknas alltid i svensk tid
  const nu = new Date(new Date().toLocaleString('en-US', { timeZone: 'Europe/Stockholm' }));
  const f = (o) => new Intl.DateTimeFormat('sv-SE', o), lang = f({ weekday: 'long', day: 'numeric', month: 'long' }), manad = f({ month: 'long' });
  const stor = (s) => s[0].toUpperCase() + s.slice(1), kr = (n) => `${n.toLocaleString('sv-SE')} kr`;
  // Solnedgång i Stockholm, på minuten när (solens deklination och tidsekvation)
  function solNer(d) {
    const r = Math.PI / 180, lat = 59.33, lon = 18.07, J = Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5 + 2440587.5 - 2451545 + 0.0008 + 0.5 - lon / 360;
    const M = (357.5291 + 0.98560028 * J) % 360, C = 1.9148 * Math.sin(M * r) + 0.02 * Math.sin(2 * M * r) + 0.0003 * Math.sin(3 * M * r), l = (M + C + 282.9372) % 360;
    const mitt = J + 0.0053 * Math.sin(M * r) - 0.0069 * Math.sin(2 * l * r), dek = Math.asin(Math.sin(l * r) * Math.sin(23.44 * r));
    const H = Math.acos((Math.sin(-0.833 * r) - Math.sin(lat * r) * Math.sin(dek)) / (Math.cos(lat * r) * Math.cos(dek))) / r;
    return new Intl.DateTimeFormat('sv-SE', { hour: '2-digit', minute: '2-digit', timeZone: 'Europe/Stockholm' }).format((mitt + H / 360 + 2451545 - 2440587.5) * 864e5).replace(':', '.');
  }
  // Bord släpps den första varje månad klockan 10: då öppnar nästa månad
  const slappt = nu.getDate() > 1 || nu.getHours() >= 10 ? 1 : 0, forsta = (n) => new Date(nu.getFullYear(), nu.getMonth() + n, 1);
  const last = forsta(slappt + 1), slapps = forsta(slappt), slappText = `${stor(manad.format(last))} släpps ${lang.format(slapps)} klockan 10`;
  if ($('#solrad')) { const t = solNer(nu); $('#solrad').textContent = `I dag går solen ner klockan ${t}. ${t < '18.00' ? 'Ljusen är redan tända när du kommer.' : t < '19.30' ? 'Kom till klockan 18, så ser du den försvinna.' : 'Du hinner se den försvinna medan du äter.'}`; }
  if ($('#slapprad')) $('#slapprad').textContent = slappText;

  // Bokning
  const bok = $('#bokning'); if (!bok) return;
  const HANDPENNING = 1000, las = (n) => bok.elements[n].value, idag = new Date(nu.getFullYear(), nu.getMonth(), nu.getDate());
  const stangt = (d) => d.getDay() < 2, fullt = (d) => d - idag < 9 * 864e5 || (d.getDate() * 7 + d.getMonth() * 3) % 5 < 3 || d.getDay() === 6;
  let vald = null, visad = 0;
  const flikar = [0, 1, 2].map((n) => { const b = document.createElement('button'); b.type = 'button'; b.textContent = stor(manad.format(forsta(n))); b.addEventListener('click', () => { visad = n; kalender(); }); return b; });
  $('.manader').append(...flikar);
  function kalender() {
    flikar.forEach((b, n) => b.setAttribute('aria-pressed', n === visad));
    const ruta = $('.kalender'), d1 = forsta(visad); ruta.replaceChildren(); ruta.hidden = visad > slappt;
    if (visad > slappt) { $('#kaltips').textContent = `${stor(manad.format(d1))} släpps ${lang.format(forsta(visad - 1))} klockan 10.`; return; }
    for (const v of ['mån', 'tis', 'ons', 'tors', 'fre', 'lör', 'sön']) { const s = document.createElement('span'); s.className = 'vd'; s.textContent = v; s.setAttribute('aria-hidden', 'true'); ruta.append(s); }
    let lediga = 0;
    for (const d = new Date(d1); d.getMonth() === d1.getMonth(); d.setDate(d.getDate() + 1)) {
      const dag = new Date(d), b = document.createElement('button'), av = stangt(dag) || dag < idag, full = !av && fullt(dag); if (!av && !full) lediga++;
      b.type = 'button'; b.textContent = dag.getDate(); b.disabled = av; b.classList.toggle('full', full); b.setAttribute('aria-pressed', +dag === +vald);
      b.setAttribute('aria-label', `${lang.format(dag)}${av ? (stangt(dag) ? ', stängt' : '') : full ? ', fullbokat, kö finns' : ', ledigt'}`);
      if (dag.getDate() === 1) b.style.gridColumn = (dag.getDay() + 6) % 7 + 1;
      b.addEventListener('click', () => { vald = dag; $$('.kalender button').forEach((x) => x.setAttribute('aria-pressed', x === b)); rita(); });
      ruta.append(b);
    }
    const ko = $('.full', ruta) ? ' Överstrukna datum har kö.' : '';
    $('#kaltips').textContent = lediga ? `${lediga} ${lediga > 1 ? 'kvällar har' : 'kväll har'} lediga bord.${ko}` : ko ? `Alla kvällar är fullbokade.${ko}` : 'Inga fler kvällar den här månaden.';
  }
  function gaster() {
    const g = +las('gaster'), ruta = $('#allergier');
    while (ruta.children.length > g) ruta.lastChild.remove();
    while (ruta.children.length < g) {
      const n = ruta.children.length + 1, r = document.createElement('div'), l = document.createElement('label'), i = document.createElement('input');
      r.className = 'gast'; i.id = l.htmlFor = `gast${n}`; i.type = 'text'; i.autocomplete = 'off'; if (n === 1) i.placeholder = 'Till exempel skaldjur'; l.textContent = n === 1 ? 'Du' : `Gäst ${n}`; r.append(l, i); ruta.append(r);
    }
  }
  const ko = () => !!vald && fullt(vald);
  function rita() {
    const g = +las('gaster'); $('.klart', bok).hidden = true;
    $('#k-dag').textContent = vald ? stor(lang.format(vald)) : 'Välj en kväll';
    $('#k-rad').textContent = `${g} ${g > 1 ? 'gäster' : 'gäst'}, klockan ${las('tid')}, ${las('plats').toLowerCase()}`;
    $('#k-sol').textContent = vald ? `Solen går ner ${solNer(vald)}` : '';
    $('#k-hp').textContent = ko() ? 'Att betala nu' : g > 1 ? `Handpenning, ${g} × ${kr(HANDPENNING)}` : 'Handpenning';
    $('#k-sum').textContent = ko() ? kr(0) : kr(g * HANDPENNING);
    $('#k-villkor').textContent = ko() ? 'Kvällen är fullbokad. Blir ett bord ledigt får du ett mejl och har tre timmar på dig att tacka ja.' : 'Dras av från notan. Du får tillbaka allt om du avbokar senast 48 timmar innan.';
    $('button[type=submit]', bok).textContent = ko() ? 'Ställ dig i kön' : 'Boka och betala handpenning';
  }
  bok.addEventListener('change', (e) => { if (e.target.type !== 'radio') return; if (e.target.name === 'gaster') gaster(); rita(); });
  visad = [...Array(31)].some((_, i) => { const d = new Date(nu.getFullYear(), nu.getMonth(), i + 1); return d.getMonth() === nu.getMonth() && d >= idag && !stangt(d) && !fullt(d); }) ? 0 : slappt;
  gaster(); kalender(); rita();
  bok.addEventListener('submit', (e) => {
    e.preventDefault(); const k = $('.klart', bok); k.hidden = true;
    if (!vald) { $('#kaltips').textContent = 'Välj en kväll först.'; ($('.kalender button:not(:disabled, .full)') || $('.manader button')).focus(); return; }
    if (!giltig(bok)) return;
    k.textContent = `${ko() ? `Tack ${las('namn').trim()}. Här hade du fått en plats i kön.` : `Tack ${las('namn').trim()}. Här hade du betalat handpenningen och fått en bekräftelse.`} Det här är en demo, så inget är bokat, betalt eller skickat.`; k.hidden = false; k.focus();
  });
})();

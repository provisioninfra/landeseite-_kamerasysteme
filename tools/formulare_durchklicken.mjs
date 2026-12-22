import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
const b = await chromium.launch();
async function eine(pf) {
  const ctx = await b.newContext({ viewport: { width: 1000, height: 800 }, locale: 'de-DE' }); const p = await ctx.newPage(); let post = 0;
  await p.route('**/*', r => { const u = new URL(r.request().url()); if (r.request().method() === 'POST' && u.hostname.endsWith('provision-infra.de')) { post++; return r.abort(); } return r.continue(); });
  await p.goto('https://provision-infra.de' + pf, { waitUntil: 'load', timeout: 60000 }); await p.addStyleTag({ content: '#BorlabsCookieBox,#BorlabsCookieWidget,.brlbs-cmpnt-container{display:none!important}' }); await p.waitForTimeout(2500);
  const log = [];
  for (let s = 0; s < 12; s++) {
    // aktiver Schritt = Felder, die im Formular wirklich im Blick liegen
    const akt = await p.evaluate(() => { const f = document.querySelector('form[id^=gform]'); const R = f.getBoundingClientRect();
      const a = [...f.querySelectorAll('.gfield')].filter(e => { const r = e.getBoundingClientRect(); const m = document.elementFromPoint(Math.min(innerWidth - 2, r.left + r.width / 2), Math.min(innerHeight - 2, r.top + Math.min(20, r.height / 2))); return r.height > 0 && m && e.contains(m); });
      return a.map(e => ({ id: e.id, label: (e.querySelector('.gfield_label,legend') || {}).innerText, typ: [...e.querySelectorAll('input,select,textarea')].map(i => i.type + (i.checked ? '*' : '')).join(',').slice(0, 60), gueltig: e.className.match(/active|current|error/g) })); });
    if (!akt.length) { log.push('kein Feld'); break; }
    log.push(akt.map(a => `${a.id} „${(a.label || '').trim().slice(0, 45)}“ ${a.typ}`).join(' & '));
    for (const a of akt) {
      const feld = p.locator('#' + a.id);
      if (/radio|checkbox/.test(a.typ)) await feld.locator('.gchoice label').first().click({ timeout: 3000 }).catch(e => log.push('Klick: ' + String(e).slice(0, 80)));
      else if (/select/.test(a.typ)) await feld.locator('select').selectOption({ index: 1 }).catch(() => {});
      else { const i = feld.locator('input:visible,textarea:visible').first(); const t = await i.getAttribute('type').catch(() => ''); await i.fill(t === 'email' ? 'test@example.com' : t === 'tel' ? '0151 00000000' : t === 'number' ? '20' : 'Test').catch(() => {}); }
    }
    await p.waitForTimeout(1200);
    const wt = p.locator('form[id^=gform] button:visible').filter({ hasText: /Weiter/ }).first(); const sub = p.locator('form[id^=gform] [type=submit]:visible').first();
    const jetzt = await p.evaluate(id => { const e = document.getElementById(id); const r = e.getBoundingClientRect(); const m = document.elementFromPoint(r.left + r.width / 2, r.top + Math.min(20, r.height / 2)); return !!(r.height && m && e.contains(m)); }, akt[0].id);
    if (!jetzt) continue;                               // automatisch weitergesprungen
    if (await wt.count()) { await wt.click({ timeout: 3000 }).catch(e => log.push('Weiter: ' + String(e).slice(0, 90))); await p.waitForTimeout(900); }
    else { log.push('ENDE, Absende-Knopf sichtbar: ' + (await sub.count() ? await sub.evaluate(e => e.innerText || e.value) : 'nein')); break; }
  }
  await p.screenshot({ path: `shots/ende_${pf.replace(/\//g, '')}.png` }); console.log('##', pf, '| POSTs an die Seite blockiert:', post); log.forEach((l, i) => console.log('  ', i + 1, l)); await ctx.close();
}
async function cookies() {
  const ctx = await b.newContext({ locale: 'de-DE' }); const p = await ctx.newPage(); const g = new Set(); p.on('request', r => { const h = new URL(r.url()).hostname; if (!/provision-infra/.test(h)) g.add(h); });
  await p.goto('https://provision-infra.de/kontakt/', { waitUntil: 'load', timeout: 60000 }); await p.waitForTimeout(6000);
  console.log('## ohne Einwilligung | Cookies:', (await ctx.cookies()).map(c => c.name + '@' + c.domain).join(', ') || 'keine', '| fremde Hosts:', [...g].join(', '));
  console.log('   Cookie-Fenster sichtbar:', await p.evaluate(() => { const e = document.querySelector('.brlbs-cmpnt-container, #BorlabsCookieBox'); return !!e && e.innerText.trim().slice(0, 100); }), '| Consent-Status:', await p.evaluate(() => JSON.stringify((window.dataLayer || []).filter(x => x[0] === 'consent').map(x => [x[1], x[2]])).slice(0, 500)));
}
await Promise.all([...['/kontakt/', '/kontakt-kamerasysteme/', '/kontakt-kombiniert/'].map(x => eine(x).catch(e => console.log(x, String(e).slice(0, 200)))), cookies().catch(e => console.log(String(e).slice(0, 200)))]);
await b.close();

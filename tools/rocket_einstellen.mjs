// Schaltet in WP Rocket Kästchen aus (AUS=a,b) oder ein (AN=a,b), speichert das Formular und liest die Werte zurück.
// Rückgängig (22.12.2026): AN=lazyload_css_bg_img,auto_preload_fonts node rocket_einstellen.mjs, danach beide Caches leeren
import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
const AN = (process.env.AN || '').split(',').filter(Boolean); const AUS = [...(process.env.AUS || '').split(',').filter(Boolean), ...AN];
const b = await chromium.launch(); const ctx = await b.newContext({ storageState: 'state.json', locale: 'de-DE' }); const p = await ctx.newPage();
async function lade() {
  for (let v = 0; v < 6; v++) {
    const a = await p.goto('https://provision-infra.de/wp-admin/options-general.php?page=wprocket', { waitUntil: 'domcontentloaded', timeout: 90000 });
    if (a && a.status() === 429) { console.log('429, warte 45 s'); await p.waitForTimeout(45000); continue; }
    break;
  }
  if (/wp-login/.test(p.url())) { console.log('SESSION EXPIRED'); process.exit(2); }
  await p.waitForTimeout(2500);
}
await lade();
const vorher = await p.evaluate(ks => Object.fromEntries(ks.map(k => [k, (document.querySelector(`input[name="wp_rocket_settings[${k}]"]`) || {}).checked])), AUS);
console.log('vorher:', JSON.stringify(vorher));
for (const k of AUS) { const el = p.locator(`input[name="wp_rocket_settings[${k}]"]`); if (await el.count() === 0) { console.log('Feld fehlt:', k); process.exit(1); } const soll = AN.includes(k); if (await el.isChecked() !== soll) await el.evaluate(e => e.click()); }
const nachUncheck = await p.evaluate(ks => Object.fromEntries(ks.map(k => [k, (document.querySelector(`input[name="wp_rocket_settings[${k}]"]`) || {}).checked])), AUS);
console.log('im Formular:', JSON.stringify(nachUncheck));
// Speichern über den Formular-Submit (Button „Änderungen speichern“)
const submit = p.locator('#wpr-options-submit, form#wpr-settings input[type=submit], input[type=submit][name=submit]').first();
await Promise.all([p.waitForNavigation({ waitUntil: 'domcontentloaded', timeout: 120000 }).catch(() => {}), submit.evaluate(e => e.click())]);
await p.waitForTimeout(3000);
console.log(new Date().toISOString().slice(11, 19), 'UTC gespeichert, Seite:', p.url().replace(/.*wp-admin\//, ''));
await lade();
const nachher = await p.evaluate(ks => Object.fromEntries(ks.map(k => [k, (document.querySelector(`input[name="wp_rocket_settings[${k}]"]`) || {}).checked])), AUS);
console.log('nachher (neu geladen):', JSON.stringify(nachher));
await b.close();

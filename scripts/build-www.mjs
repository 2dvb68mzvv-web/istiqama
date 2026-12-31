// Prépare le dossier www/ utilisé par l'app iOS (Capacitor).
// La version web (GitHub Pages) reste servie depuis la racine du dépôt, sans changement.
// Horaires de prière : seulement ceux des mosquées de mosques.js (calendriers officiels) ; mosque_times.json n'est pas embarqué.
import { cpSync, mkdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';

const out = 'www';
rmSync(out, { recursive: true, force: true });
mkdirSync(out, { recursive: true });

for (const file of ['index.html', 'app.js', 'adhkar.js', 'hadiths.js', 'mosques.js', 'kahf.js', 'native.js', 'style.css', 'manifest.webmanifest']) {
  cpSync(file, `${out}/${file}`);
}
cpSync('assets', `${out}/assets`, { recursive: true });
// Runtime Capacitor (registerPlugin) : seulement dans l'app, pas sur le site web.
cpSync('node_modules/@capacitor/core/dist/capacitor.js', `${out}/capacitor.js`);

let html = readFileSync('index.html', 'utf8');
// La version (?v=…) change à chaque mise à jour du site : on cherche la balise quelle que soit sa version
const appTag = (html.match(/<script src="app\.js\?v=\d+" defer><\/script>/) || [])[0];
if (!appTag) throw new Error('Balise app.js introuvable dans index.html');
html = html
  .replace('<link rel="manifest" href="manifest.webmanifest"/>', '')
  .replace(appTag, '<script src="capacitor.js"></script>\n  <script src="native.js"></script>\n  ' + appTag);
writeFileSync(`${out}/index.html`, html);
console.log('www/ prêt');

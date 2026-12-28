/* Istiqama — couche native iOS (Capacitor).
   Ce fichier n'est chargé que dans l'app iOS (voir scripts/build-www.mjs).
   Sur le site web, window.IstiqamaNative n'existe pas et app.js garde son comportement d'origine. */
'use strict';
(function () {
  const cap = window.Capacitor;
  if (!cap || typeof cap.isNativePlatform !== 'function' || !cap.isNativePlatform()) return;
  const plugin = name => cap.registerPlugin(name);
  const LocalNotifications = plugin('LocalNotifications');
  const Haptics = plugin('Haptics');
  const Filesystem = plugin('Filesystem');
  const Share = plugin('Share');
  const App = plugin('App');
  const WidgetBridge = plugin('WidgetBridge'); // plugin local de l'app (ios/App/App/WidgetBridgePlugin.swift)

  const MIRROR = { path: 'istiqama/donnees.json', directory: 'LIBRARY' };
  // Identifiants : rappels répétés fixes, rappels datés = base + numéro du jour (tout est reprogrammé à chaque fois)
  const IDS = { friday: 2, morning: 3, eveningAdhkar: 4, weekly: 5, weeklyNext: 6, mosqueEnd: 7, quranBase: 100, journalBase: 200, prayerBase: 300 };
  const DAYS_AHEAD = 21; // 3 + 2 + 2×21 = 47 notifications au plus (iOS en garde 64)
  // Avec les rappels de prière : 7 jours pour tout, soit 3 + 3 + 2×7 + 5×7 = 55 au plus
  const PRAYER_DAYS = 7, SHORT_DAYS = 7;
  const PRAYER_NAMES = ['Fajr', 'Dhuhr', 'Asr', 'Maghrib', 'Isha'];

  let mirrorTimer = null, mirrorPending = null, lastSignature = '', lastStatus = null, widgetTimer = null, lastWidget = '';

  // ---------- Vibrations ----------
  function haptic(kind) {
    try {
      if (kind === 'success') Haptics.notification({ type: 'SUCCESS' });
      else if (kind === 'medium') Haptics.impact({ style: 'MEDIUM' });
      else Haptics.impact({ style: 'LIGHT' });
    } catch (e) { /* sans effet si indisponible */ }
  }

  // ---------- Copie automatique des données (dossier Library de l'app, inclus dans la sauvegarde iCloud de l'iPhone) ----------
  async function writeMirror(snapshot) {
    await Filesystem.writeFile({ ...MIRROR, data: JSON.stringify(snapshot), encoding: 'utf8', recursive: true });
  }
  function saveMirror(snapshot) {
    mirrorPending = snapshot;
    clearTimeout(mirrorTimer);
    mirrorTimer = setTimeout(flushMirror, 400);
  }
  async function flushMirror() {
    clearTimeout(mirrorTimer);
    const snap = mirrorPending; mirrorPending = null;
    if (!snap) return;
    try { await writeMirror(snap); } catch (e) { console.warn('Copie automatique impossible', e); }
  }
  async function loadMirror() {
    try {
      const r = await Filesystem.readFile({ ...MIRROR, encoding: 'utf8' });
      return typeof r.data === 'string' ? JSON.parse(r.data) : null;
    } catch (e) { return null; }
  }

  // ---------- Export : fichier JSON + feuille de partage iOS ----------
  async function shareBackup(filename, content) {
    const written = await Filesystem.writeFile({ path: filename, data: content, directory: 'CACHE', encoding: 'utf8' });
    try {
      await Share.share({ title: 'Sauvegarde Istiqama', files: [written.uri], dialogTitle: 'Enregistrer la sauvegarde' });
      return true;
    } catch (e) {
      if (/cancel/i.test(String(e?.message || e))) return false; // partage annulé
      throw e;
    }
  }

  // ---------- Notifications ----------
  async function permission(request) {
    try {
      let p = await LocalNotifications.checkPermissions();
      if (p.display === 'granted') return 'granted';
      if (request && p.display !== 'denied') p = await LocalNotifications.requestPermissions();
      return p.display;
    } catch (e) { return 'denied'; }
  }

  const hm = t => (/^\d{2}:\d{2}$/.test(t || '') ? t.split(':').map(Number) : null);

  // ctx : ce qui est déjà noté aujourd'hui { quranPages, prayerCount, done, total }, fourni par app.js
  function buildPlan(state, ctx = {}, now = new Date()) {
    const n = state.settings.notif || {};
    const out = [];
    let t;
    const repeat = (id, on, title, body, tab, open) => out.push({ id, title, body, schedule: { on, allowWhileIdle: true }, extra: open ? { tab, open } : { tab } });
    if (n.morning && (t = hm(n.morningTime))) repeat(IDS.morning, { hour: t[0], minute: t[1] }, 'Adhkar du matin 🌅', 'Prends quelques minutes pour tes adhkar du matin.', 'religion', 'adhkar:matin');
    if (n.eveningAdhkar && (t = hm(n.eveningAdhkarTime))) repeat(IDS.eveningAdhkar, { hour: t[0], minute: t[1] }, 'Adhkar du soir 🌙', 'C’est le moment de tes adhkar du soir.', 'religion', 'adhkar:soir');
    if (n.friday && (t = hm(n.fridayTime))) repeat(IDS.friday, { weekday: 6, hour: t[0], minute: t[1] }, 'C’est vendredi 🕌', 'Ghusl, siwak, Al-Kahf, salawat… Ta liste des sounnahs de Jumu’a t’attend.', 'religion');

    // Bilan de la semaine : le prochain dimanche avec le résumé calculé par app.js (ctx.week), puis le suivant en texte générique
    if (n.weekly && (t = hm(n.weeklyTime))) {
      const at = new Date(now);
      at.setHours(t[0], t[1], 0, 0);
      at.setDate(at.getDate() + ((7 - at.getDay()) % 7));
      if (at.getTime() <= now.getTime() + 30000) at.setDate(at.getDate() + 7);
      const ymd = `${at.getFullYear()}-${String(at.getMonth() + 1).padStart(2, '0')}-${String(at.getDate()).padStart(2, '0')}`;
      const generic = 'Prends un moment pour faire le point sur ta semaine dans Istiqama.';
      const body = ctx.week && ctx.week.date === ymd ? ctx.week.body : generic;
      out.push({ id: IDS.weekly, title: 'Ton bilan de la semaine 📊', body, schedule: { at, allowWhileIdle: true }, extra: { tab: 'reports' } });
      const next = new Date(at); next.setDate(next.getDate() + 7);
      out.push({ id: IDS.weeklyNext, title: 'Ton bilan de la semaine 📊', body: generic, schedule: { at: next, allowWhileIdle: true }, extra: { tab: 'reports' } });
    }

    // Heures de prière de la mosquée choisie (ctx.mosque, préparé par app.js) : un rappel par prière, sur 7 jours
    const mosque = ctx.mosque && Array.isArray(ctx.mosque.days) ? ctx.mosque : null;
    const prayersOn = !!(n.prayers && mosque && mosque.days.length);
    if (prayersOn) {
      const off = [0, 5, 10, 15, 20, 30].includes(Number(n.offset)) ? Number(n.offset) : 0;
      mosque.days.slice(0, PRAYER_DAYS).forEach((day, di) => {
        const [y, mo, d] = day.date.split('-').map(Number);
        PRAYER_NAMES.forEach((p, pi) => {
          if (n.perPrayer && n.perPrayer[p] === false) return;
          const jumua = p === 'Dhuhr' && Array.isArray(day.jumua) && day.jumua.length ? day.jumua : null;
          const time = jumua ? jumua[0] : day.times && day.times[p];
          const tt = hm(time);
          if (!tt) return;
          const at = new Date(y, mo - 1, d, tt[0], tt[1] - off, 0, 0);
          if (at.getTime() <= now.getTime() + 30000) return;
          const label = jumua ? 'Jumu’a' : p;
          const title = `🕌 ${label} · ${jumua ? jumua.join(' et ') : time}`;
          const body = off ? `${label} dans ${off} minutes · ${mosque.name}`
            : jumua ? `C’est l’heure de la prière du vendredi · ${mosque.name}` : `C’est l’heure de la prière · ${mosque.name}`;
          out.push({ id: IDS.prayerBase + di * 5 + pi, title, body, schedule: { at, allowWhileIdle: true }, extra: { tab: 'religion' } });
        });
      });
      // Fin des horaires embarqués : prévenir le dernier soir qu'une mise à jour de l'app est nécessaire
      if (mosque.until && mosque.days.some(x => x.date === mosque.until)) {
        const [y, mo, d] = mosque.until.split('-').map(Number);
        const at = new Date(y, mo - 1, d, 20, 30, 0, 0);
        if (at.getTime() > now.getTime() + 30000) out.push({ id: IDS.mosqueEnd, title: 'Horaires de ta mosquée', body: 'Les horaires enregistrés s’arrêtent ce soir. Mets à jour Istiqama pour recevoir la suite.', schedule: { at, allowWhileIdle: true }, extra: { tab: 'home' } });
      }
    }

    // Rappels datés, jour par jour : celui d'aujourd'hui dépend de ce qui est déjà noté
    const daysAhead = prayersOn ? SHORT_DAYS : DAYS_AHEAD;
    const daily = (key, base, make) => {
      const tt = hm(n[key + 'Time']);
      if (!n[key] || !tt) return;
      for (let i = 0; i < daysAhead; i++) {
        const at = new Date(now);
        at.setDate(at.getDate() + i);
        at.setHours(tt[0], tt[1], 0, 0);
        if (at.getTime() <= now.getTime() + 30000) continue;
        const c = make(i === 0);
        if (c) out.push({ id: base + i, title: c.title, body: c.body, schedule: { at, allowWhileIdle: true }, extra: { tab: c.tab } });
      }
    };
    daily('quran', IDS.quranBase, isToday => (isToday && ctx.quranPages > 0 ? null
      : { title: 'Coran 📖', body: 'As-tu lu des pages du Coran aujourd’hui ? Note-les dans Istiqama.', tab: 'religion' }));
    daily('evening', IDS.journalBase, isToday => {
      const generic = { title: 'Istiqama', body: 'As-tu noté ta journée ? Prières, Coran, dhikr et habitudes.', tab: 'home' };
      if (!isToday) return generic;
      const p = ctx.prayerCount || 0;
      if (p >= 5 && ctx.total && ctx.done >= ctx.total) return null; // tout est déjà rempli
      if (!ctx.done) return { title: 'Istiqama', body: 'Tu n’as encore rien noté aujourd’hui. Prends une minute pour ta journée.', tab: 'home' };
      if (p < 5) return { title: 'Istiqama', body: `${p} prière${p > 1 ? 's' : ''} notée${p > 1 ? 's' : ''} sur 5. Complète ta journée dans Istiqama.`, tab: 'religion' };
      return { title: 'Istiqama', body: 'Tes prières sont notées. Pense au Coran, au dhikr et à tes habitudes.', tab: 'home' };
    });
    return out;
  }

  async function reschedule(state, { force = false, ctx = {} } = {}) {
    const n = state.settings.notif || {};
    const wanted = ['evening', 'quran', 'morning', 'eveningAdhkar', 'friday', 'weekly', 'prayers'].some(k => n[k]);
    const plan = buildPlan(state, ctx);
    const signature = JSON.stringify(plan);
    if (!force && signature === lastSignature && lastStatus) return lastStatus;
    let perm = wanted ? await permission(false) : 'not-needed';
    try {
      const pending = await LocalNotifications.getPending();
      if (pending.notifications?.length) await LocalNotifications.cancel({ notifications: pending.notifications.map(x => ({ id: x.id })) });
      if (wanted && perm === 'granted' && plan.length) await LocalNotifications.schedule({ notifications: plan });
      lastSignature = signature;
    } catch (e) {
      console.warn('Programmation des notifications impossible', e);
      perm = 'error';
    }
    lastStatus = { permission: perm, count: wanted && perm === 'granted' ? plan.length : 0 };
    return lastStatus;
  }

  // ---------- Widgets d'écran d'accueil : bilan partagé via l'App Group ----------
  function updateWidget(summary) {
    clearTimeout(widgetTimer);
    widgetTimer = setTimeout(() => {
      const json = JSON.stringify(summary);
      const key = json.replace(/"updatedAt":"[^"]*",?/, '');
      if (key === lastWidget) return;
      WidgetBridge.setSummary({ json }).then(() => { lastWidget = key; }).catch(e => console.warn('Widget non mis à jour', e));
    }, 800);
  }

  // ---------- Avis et partage de l'app ----------
  const STORE_URL = 'https://apps.apple.com/app/id6849672504';
  function requestReview() {
    return WidgetBridge.requestReview().catch(e => console.warn('Demande de note impossible', e));
  }
  function openStorePage(review) {
    return WidgetBridge.openStorePage({ review: !!review }).catch(e => console.warn('App Store inaccessible', e));
  }
  // Image (PNG en base64, sans préfixe data:) partagée via la feuille de partage iOS : Snapchat, WhatsApp, Instagram…
  async function shareImage(filename, base64, text) {
    const written = await Filesystem.writeFile({ path: filename, data: base64, directory: 'CACHE' });
    try {
      await Share.share({ title: 'Istiqama', text, url: STORE_URL, files: [written.uri], dialogTitle: 'Partager' });
      return true;
    } catch (e) {
      if (/cancel/i.test(String(e?.message || e))) return false;
      throw e;
    }
  }
  // Partage ciblé : Snapchat (Creative Kit), WhatsApp (texte + lien), Messages (image + texte)
  async function writeImage(filename, base64) {
    const w = await Filesystem.writeFile({ path: filename, data: base64, directory: 'CACHE' });
    return w.uri;
  }
  function shareTargets() {
    return WidgetBridge.shareTargets().catch(() => ({ snapchat: false, snapReady: false, whatsapp: false, messages: false, testflight: false }));
  }
  function shareSnapchat(uri, caption, url) { return WidgetBridge.shareSnapchat({ uri, caption, url }); }
  function shareWhatsApp(text) { return WidgetBridge.shareWhatsApp({ text }); }
  function shareMessages(uri, text) { return WidgetBridge.shareMessages({ uri, text }); }
  // Feuille de partage iOS : mode 'image-url' (image + lien) ou 'url' (lien seul)
  async function shareSnapSheet(uri, url, mode, text) {
    try { await WidgetBridge.shareSheet({ uri, url, mode, text }); return true; }
    catch (e) { if (/cancel/i.test(String(e?.message || e))) return false; throw e; }
  }
  async function shareFile(uri, text) {
    try { await Share.share({ title: 'Istiqama', text, url: STORE_URL, files: [uri], dialogTitle: 'Partager' }); return true; }
    catch (e) { if (/cancel/i.test(String(e?.message || e))) return false; throw e; }
  }

  async function shareApp() {
    try {
      await Share.share({
        title: 'Istiqama',
        text: 'Je suis ma pratique au quotidien avec Istiqama : prières, Coran, adhkar et habitudes. Gratuit, sans compte et sans pub 🤍',
        url: STORE_URL,
        dialogTitle: 'Partager Istiqama'
      });
      return true;
    } catch (e) {
      if (/cancel/i.test(String(e?.message || e))) return false;
      throw e;
    }
  }

  // ---------- Événements de l'app ----------
  function init(hooks) {
    LocalNotifications.addListener('localNotificationActionPerformed', ev => {
      const extra = ev?.notification?.extra || {};
      hooks.openTab?.(extra.tab || 'home', extra.date, extra.open);
    });
    // Appui sur un widget : istiqama://religion, istiqama://reports…
    App.addListener('appUrlOpen', ({ url }) => {
      try { const u = new URL(url); if (u.protocol === 'istiqama:') hooks.openTab?.(u.host || u.pathname.replace(/\//g, '') || 'home'); } catch (e) { /* lien ignoré */ }
    });
    App.addListener('appStateChange', ({ isActive }) => {
      if (!isActive) { flushMirror(); return; }
      hooks.onResume?.();
    });
  }

  window.IstiqamaNative = { isNative: true, haptic, saveMirror, flushMirror, loadMirror, shareBackup, permission, reschedule, buildPlan, updateWidget, init, requestReview, openStorePage, shareApp, shareImage, writeImage, shareTargets, shareSnapchat, shareWhatsApp, shareMessages, shareFile, shareSnapSheet, get status() { return lastStatus; } };
})();

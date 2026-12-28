# Istiqama sur l'App Store — guide et checklist

La version web (GitHub Pages) reste à la racine du dépôt et ne change pas.
L'app iOS est construite à partir des mêmes fichiers, avec en plus `native.js`, qui n'est chargé que dans l'app.

## Ce que l'app iOS ajoute par rapport au site

Ces ajouts servent à passer la règle 4.2 d'Apple (une app doit apporter plus qu'un site web) :

- **Widgets d'écran d'accueil** : « Aujourd'hui » (prières du jour, Coran, istighfar, dhikr) en petit et moyen format, et « Bilan de la semaine » (prières sur 7 jours avec un graphique, Coran, dhikr). Des versions pour l'écran verrouillé existent aussi. Un appui ouvre l'app sur le bon onglet.
- **Rappels** (Paramètres → Notifications), chacun à l'heure choisie : noter sa journée (le texte s'adapte à ce qui est déjà noté, et il n'y a pas de rappel si tout est rempli), « As-tu lu des pages du Coran aujourd'hui ? » (sauté si des pages sont déjà notées), adhkar du matin, adhkar du soir, vendredi. L'accueil invite à les activer au premier lancement.
- **Copie automatique des données** dans le dossier privé de l'app. Elle est incluse dans la sauvegarde iCloud de l'iPhone. Si les données du WebView sont effacées, l'app les restaure toute seule.
- **Export de la sauvegarde** par la feuille de partage iOS (Fichiers, AirDrop, Mail…).
- **Vibrations** sur les compteurs et les cases à cocher.
- **Mode sombre natif**, écran de démarrage et icône en 1024 px.

## Fichiers ajoutés

| Fichier | Rôle |
|---|---|
| `native.js` | Pont vers iOS : notifications, widgets, copie auto, partage, vibrations |
| `ios/App/IstiqamaWidget/` | Extension widget (SwiftUI / WidgetKit), avec son Info.plist, ses entitlements et son manifeste de confidentialité |
| `ios/App/App/WidgetBridgePlugin.swift` | Petit plugin natif : l'app y dépose le bilan pour les widgets (App Group partagé) |
| `ios/App/App/App.entitlements` | App Group `group.com.istiqama.quotidien`, partagé entre l'app et les widgets |
| `capacitor.config.json`, `package.json` | Configuration Capacitor 9 |
| `scripts/build-www.mjs` | Prépare le dossier `www/` de l'app depuis les fichiers du site |
| `ios/` | Projet Xcode : iPhone seulement, portrait, iOS 16+, français |
| `ios/App/App/PrivacyInfo.xcprivacy` | Manifeste de confidentialité exigé par Apple |
| `.github/workflows/ios-testflight.yml` | Compilation sur un Mac de GitHub et envoi sur TestFlight |
| `privacy.html`, `support.html` | Pages Confidentialité et Assistance, à publier sur GitHub Pages |
| `resources/` | Icône 1024 px et écran de démarrage (redessinés à partir de l'icône actuelle) |

**Pas de calcul d'horaires** : depuis la 1.3, l'utilisateur peut choisir sa mosquée (mosques.js) pour afficher les horaires publiés par la mosquée. Depuis la 1.4 : 86 mosquées en France et en Suisse (calendriers officiels 2027, générés par `scripts/mosques/2027/build2027.py`), avec une recherche par nom, ville, code postal ou adresse, classées par code postal ; sinon la carte est masquée et Istiqama sert à suivre sa pratique. Le suivi des 5 prières reste complet (à l'heure ou en retard, lieu, en groupe ou seul, heure réelle). Le site web garde ses horaires de mosquée.

Pour retrouver tes données du site dans l'app : exporte une sauvegarde JSON depuis le site, puis restaure-la dans l'app.

---

## Checklist, dans l'ordre

### 1. Publier les pages Confidentialité et Assistance
Apple exige ces deux adresses, et l'app y renvoie depuis Paramètres → À propos.
- [ ] Mettre `privacy.html` et `support.html` sur la branche `main`.
- [ ] Vérifier qu'elles s'ouvrent :
  - https://2dvb68mzvv-web.github.io/istiqama/privacy.html
  - https://2dvb68mzvv-web.github.io/istiqama/support.html
- [ ] Facultatif : ajouter une adresse e-mail de contact dans `support.html`. Pour l'instant, la page renvoie vers les tickets GitHub.

### 2. Enregistrer les identifiants (app, widget et App Group)
Sur developer.apple.com → Certificates, IDs & Profiles → Identifiers :
- [ ] **App Group** : **+** → App Groups → description `Istiqama`, identifiant **`group.com.istiqama.quotidien`**.
- [ ] **App ID de l'app** : **+** → App IDs → App → description `Istiqama`, Bundle ID explicite **`com.istiqama.quotidien`**. Coche **App Groups**, puis Configure et choisis `group.com.istiqama.quotidien`.
- [ ] **App ID des widgets** : même chose avec **`com.istiqama.quotidien.widget`** et le même App Group.
- Les notifications locales ne demandent aucune « capability ».
- Pour changer d'identifiants, il faut les changer partout : `capacitor.config.json` (`appId`), les réglages des deux cibles dans Xcode, les deux fichiers `.entitlements`, `WidgetBridgePlugin.swift` et `IstiqamaWidget.swift` (pour l'App Group).

### 3. Créer la fiche dans App Store Connect
- [ ] appstoreconnect.apple.com → Apps → **+** → Nouvelle app.
- [ ] Plateforme iOS. Nom : **Istiqama — Mon quotidien**. Le nom seul « Istiqama » est probablement pris : une app « Istiqama – Prayer & Focus » existe déjà. Sur l'écran d'accueil, l'app s'appellera quand même « Istiqama ».
- [ ] Langue principale : Français. Bundle ID : `com.istiqama.quotidien`. SKU : `istiqama-ios`.

### 4. Compiler et envoyer sur TestFlight

**Option A : sans Mac (GitHub Actions)**
1. [ ] App Store Connect → Utilisateurs et accès → Intégrations → Clés API d'App Store Connect → **Générer une clé**, avec le rôle **Admin** (nécessaire pour la signature gérée par Apple). Télécharge le fichier `.p8` : on ne peut le télécharger qu'une fois.
2. [ ] Sur GitHub, dépôt istiqama → Settings → Secrets and variables → Actions → **New repository secret**, quatre fois :
   - `APPLE_TEAM_ID` : developer.apple.com → Membership details → Team ID
   - `ASC_KEY_ID` : l'ID de la clé créée à l'étape 1
   - `ASC_ISSUER_ID` : l'Issuer ID affiché au-dessus de la liste des clés
   - `ASC_KEY_P8` : tout le contenu du fichier `.p8`, ouvert dans un éditeur de texte
3. [ ] Onglet **Actions** → « iOS — envoi sur TestFlight » → **Run workflow** (version `1.0`).
4. [ ] La compilation prend environ 10 à 15 min. Le build apparaît ensuite dans App Store Connect → TestFlight, après un traitement d'environ 15 à 30 min.
- Les Mac de GitHub sont gratuits pour un dépôt public. Le workflow choisit automatiquement Xcode 27, exigé par Capacitor 9.

**Option B : avec un Mac**
1. [ ] Installer Xcode 27 ou plus récent, et Node.js 24.
2. [ ] Dans le dossier du dépôt : `npm ci` puis `npm run sync`.
3. [ ] Ouvrir `ios/App/App.xcodeproj`, puis cible App → Signing & Capabilities → choisir ton **Team**.
4. [ ] Product → Archive → Distribute App → App Store Connect → Upload.

### 5. Tester sur ton iPhone (TestFlight)
- [ ] Installer l'app TestFlight et ajouter ton compte comme testeur interne.
- [ ] Vérifier :
  - Accueil → « Choisir mes rappels », puis activer « Noter ma journée » à une heure proche. iOS demande l'autorisation.
  - Fermer l'app et attendre la notification. Un appui dessus ouvre l'app.
  - Noter des pages de Coran, puis vérifier que le rappel Coran du jour ne vient pas.
  - Widgets : appui long sur l'écran d'accueil → **+** → Istiqama → ajouter « Aujourd'hui » et « Bilan de la semaine ». Noter une prière dans l'app : le widget se met à jour.
  - Écran verrouillé : le personnaliser et ajouter un widget Istiqama.
  - Compteurs : vibration à chaque appui.
  - Exporter JSON : la feuille de partage s'ouvre. Restaurer JSON : le sélecteur de fichiers s'ouvre.
  - Barre d'état lisible (texte clair), encoche et barre du bas bien gérées.

### 6. Remplir la fiche App Store
- [ ] **Captures d'écran** : 6 captures prêtes au format iPhone 6,9 pouces (1320 × 2868) dans `appstore/captures/` : accueil, prières du jour, bilans, calendrier, habitudes, rappels. Elles montrent des données d'exemple. Glisse-les dans App Store Connect, dans la section iPhone 6,9 pouces. Tu peux ajouter plus tard une capture de tes widgets, prise sur ton iPhone.
- [ ] **Sous-titre** (30 car. max) : `Prières, Coran et habitudes`
- [ ] **Texte promotionnel** : `Suis tes prières, ta lecture du Coran, tes dhikr et tes habitudes, jour après jour. Privé, hors ligne, sans compte.`
- [ ] **Mots-clés** (100 car. max) : `priere,salat,coran,dhikr,istighfar,habitudes,suivi,tracker,jumua,sunnah,muslim,tasbih,regularite`
- [ ] **Description** :

> Istiqama t'aide à rester constant au quotidien, sans compte et sans publicité.
>
> PRIÈRES
> • Les cinq prières de la journée : à l'heure ou en retard
> • À la mosquée ou à la maison, en groupe ou seul, avec l'heure réelle
> • Copie en un geste des prières de la veille
>
> CORAN ET DHIKR
> • Pages lues chaque jour, page actuelle et lectures complètes
> • Compteurs d'istighfar et de dhikr avec raccourcis +10, +33, +100
>
> WIDGETS ET RAPPELS
> • Ton bilan du jour et de la semaine directement sur l'écran d'accueil et l'écran verrouillé
> • Rappels des adhkar du matin et du soir
> • « As-tu lu des pages du Coran aujourd'hui ? »
> • Rappel du soir pour noter ta journée, adapté à ce que tu as déjà rempli
>
> VENDREDI
> • Liste des sounnahs de Jumu'a avec leurs références
> • Rappel le vendredi matin
>
> HABITUDES
> • Siwak, huile de nigelle, fil dentaire et tes propres habitudes
> • Cases à cocher, compteurs ou quantités
>
> CALENDRIERS ET BILANS
> • Calendriers mensuels et annuels, habitude par habitude ou tous ensemble
> • Totaux, moyennes, comparaisons et records
> • Un jour non renseigné n'est jamais compté comme un échec
>
> PRIVÉ PAR CONCEPTION
> • Tes données restent sur ton iPhone
> • Copie automatique incluse dans la sauvegarde iCloud de l'appareil
> • Export et restauration en un fichier JSON
> • Aucune donnée collectée, aucun compte, aucune publicité

- [ ] **Catégorie** : Style de vie (secondaire : Productivité). **Prix** : gratuit.
- [ ] **URL d'assistance** : https://2dvb68mzvv-web.github.io/istiqama/support.html
- [ ] **URL de confidentialité** : https://2dvb68mzvv-web.github.io/istiqama/privacy.html
- [ ] **Copyright** : `2026 <ton nom>`

### 7. Confidentialité et classification
- [ ] App Privacy → « Collectez-vous des données ? » → **Non**. Résultat affiché : « Données non collectées ».
- [ ] Classification par âge : répondre « Aucun » partout → **4+**.
- [ ] Chiffrement : rien à déclarer. `ITSAppUsesNonExemptEncryption = NO` est déjà dans Info.plist.

### 8. Notes pour l'équipe de vérification (en anglais)
> Istiqama is a private daily tracker for the five prayers, Quran reading, dhikr and personal habits. No account or login is required and all data stays on the device.
> Native features: Home Screen and Lock Screen widgets ("Aujourd'hui" and "Bilan de la semaine", WidgetKit, data shared through an App Group); local notifications for morning and evening adhkar, a daily Quran reading reminder (skipped when pages are already logged), an evening reminder to log the day (text adapted to what is already logged) and a Friday reminder (Home → "Choisir mes rappels", or gear icon → Notifications); haptic feedback on counters; backup export through the iOS share sheet; and an automatic on-device copy of the data, included in the iCloud device backup.
> The app intentionally shows no prayer timetable: users keep their own method or timetable app, and Istiqama tracks how they pray (on time or late, at the mosque or at home, in congregation or alone).

### 9. Soumettre
- [ ] Choisir le build TestFlight dans la version 1.0 → **Ajouter pour vérification** → Soumettre.

---

## Mettre à jour l'app plus tard
1. Modifier les fichiers du site comme d'habitude (`index.html`, `app.js`, `style.css`…).
2. Relancer le workflow avec un numéro de version plus élevé (ex. `1.1`). Le numéro de build augmente tout seul.
3. Dans App Store Connect : nouvelle version → choisir le build → soumettre.

## Prévu pour la version 1.1
- Demande de note officielle d'Apple dans l'app (après quelques jours d'utilisation, juste après avoir rempli sa journée).
- Bouton « Partager Istiqama » dans les Paramètres, avec le lien App Store (apps.apple.com/app/id6849672504).

# Refonte arrera-software.fr — TODO

> Statut : cadrage terminé, squelette technique en place. **Accueils du site principal et de Blue OS codés** (v1, d'après tes maquettes), **doc Librairy réintégrée** avec la barre commune. Prochaine étape : déposer les images ci-dessous, puis la fiche logiciel.

## Où déposer les images

Pas besoin de toucher au code : il suffit de mettre les fichiers au bon endroit (recharger la page avec Ctrl+Shift+R).

| Image | Dossier / fichier | Remarques |
|---|---|---|
| **Captures des bureaux Blue OS** (accueil Blue OS) | `backend/static/img/blueos/bureaux/` | Format 16:9, en `.webp`, `.png`, `.jpg` ou `.avif`. Ordre = nom du fichier, nom affiché = nom du fichier sans le numéro. Noms à utiliser : `1-Default.webp`, `2-Windows-Style.webp`, `3-NextStep-Style.webp` (→ « Default », « Windows Style », « NextStep Style »). Pas de limite de nombre. Détails dans `LISEZMOI.txt` du dossier. |
| Logo Arrera (barre + icône d'onglet du site et de Blue OS) | `backend/static/img/logo-arrera.webp` | Déjà en place. |
| Logo Arrera Librairy (barre de la doc Librairy) | `docs/librairy/docs/assets/logo.webp` | Déjà en place. Reconstruire la doc ensuite : `./arrera.sh docs`. |

## Décisions prises

| Sujet | Choix |
|---|---|
| Backend | **Python 3.14** + **dernière version stable de Django** (à vérifier au moment de l'installation) + PostgreSQL |
| Front | Pages rendues par **Django templates** (SEO natif) + **îlots React** (Vite) pour les parties interactives |
| Back office | **Admin Django stylé** (thème type Unfold) + éditeur Markdown avec aperçu et upload d'images |
| Logiciels | **Synchro automatique des GitHub Releases** (le site lit la dernière release et ses fichiers) |
| Blue OS | ISO hébergées sur **`storage.arrera-software.fr`** (autre VPS) ; le site lit ce serveur |
| Langues | **Français + anglais** (site, Blue OS et toutes les docs) |
| Documentation | **MkDocs**, avec **3 projets séparés** : Librairy (Python/C++), doc des logiciels, doc Blue OS |
| Style | Mélange Apple / Material 3 Expressive / GTK 4 (Libadwaita), dans l'esprit de getfedora.org |
| Hébergement | Conteneurs **Podman**. Dev : ce VPS, sans domaine. Prod : un autre serveur, derrière **NPM Plus** (déjà en place) |

### Adresses

| Contenu | Prod | Dev (ce VPS) |
|---|---|---|
| Site principal + admin | `https://arrera-software.fr` | `http://<ip>:8000` |
| Doc des logiciels | `https://arrera-software.fr/docs/` | `http://<ip>:8000/docs/` |
| Blue OS | `https://blue.arrera-software.fr` | `http://<ip>:8001` |
| Doc Blue OS | `https://blue.arrera-software.fr/docs/` | `http://<ip>:8001/docs/` |
| Librairy (Python/C++) | `https://librairy.arrera-software.fr` | `http://<ip>:8002` |
| ISO Blue OS (externe) | `https://storage.arrera-software.fr/blueos/` | idem (lecture seule) |

## Questions ouvertes

- [ ] **Arrera Markdown** : quel est son dépôt GitHub ?
- [ ] **Composants** (Neuron Network, Gazelle, Lynx, Arrera TK) : une vraie fiche chacun, ou une simple section de présentation sans téléchargement ?

### Validé

- [x] Contact : proposition de la phase 3 validée (formulaire en base + notification, bugs → Issues GitHub, ALTCHA).
- [x] Storage : ajout d'un `SHA256SUMS` par dossier et de l'index JSON sur `storage.arrera-software.fr` (à faire de ton côté, voir phase 3).
- [x] Doc des logiciels sous `arrera-software.fr/docs/`.
- [x] E-mails : envoi par **ton serveur mail** (autre VPS), en SMTP authentifié.
- [x] Blue OS a sa propre organisation GitHub : [`Arrera-Blue`](https://github.com/Arrera-Blue).
- [x] Notes de version Blue OS **rédigées dans l'admin**, pas de GitHub Releases.
- [x] Librairy : pas de plugin de traduction aujourd'hui, on ajoute `mkdocs-static-i18n` (voir phase 6).
- [x] Articles : la version anglaise est **facultative**. Sans traduction, la page EN affiche le texte français avec la mention « Article disponible en français uniquement ».

---

## Référence

### Logiciels et dépôts

| Logiciel | Dépôt GitHub |
|---|---|
| Arrera Hub | `Arrera-Software/arrera_hub` |
| Arrera Interface (I2026, I2025 LTS ; I2024 archivée) | `Arrera-Software/Arrera-Interface` |
| Arrera SIX | `Arrera-Software/Six` |
| Arrera RYLEY | `Arrera-Software/Ryley` |
| Arrera COPILOTE | `Arrera-Software/Arrera-Copilote` |
| Arrera Markdown | ? |
| Blue OS | organisation `Arrera-Blue` (ISO sur `storage.arrera-software.fr`) |
| Librairy | `Arrera-Software/librairy-website` |

### Anciennes URLs → nouvelles (redirections 301)

| Ancienne | Nouvelle |
|---|---|
| `/index` | `/` |
| `/assistant`, `/interface` | `/logiciels/` (filtré sur la catégorie) |
| `/hub`, `/hub.php` | `/logiciels/arrera-hub/` |
| `/discoverSix`, `/discoverRyley`, `/discoverCopilote` | `/logiciels/six/`, `/logiciels/ryley/`, `/logiciels/copilote/` |
| `/discoverArreraMd.php` | `/logiciels/arrera-markdown/` |
| `/docSix`, `/docRyley`, `/docCopilote` | `/docs/six/`, `/docs/ryley/`, `/docs/copilote/` |
| `/articles`, `/contact`, `/a-propos` | `/articles/`, `/contact/`, `/a-propos/` |

### Arborescence

```
arrera-software.fr                    (Django, ports dev 8000)
  /fr/ … /en/ …           Préfixe de langue sur toutes les pages
  /                       Accueil (avec un encart qui renvoie vers Blue OS)
  /logiciels/             Catalogue (filtres : assistants, interface, outils)
  /logiciels/<slug>/      Fiche logiciel + téléchargement par OS + historique des versions + lien vers la doc
  /articles/              Liste des articles (+ flux RSS par langue)
  /articles/<slug>/       Article
  /a-propos/  /contact/   Pages simples
  /docs/                  ► MkDocs « Logiciels » (SIX, Ryley, Copilote, Hub, Interface…)
  /<admin>/               Back office (unique pour tout le site, Blue OS compris)

blue.arrera-software.fr               (même Django, port dev 8001)
  /                       Accueil Blue OS, dans l'esprit getfedora.org
  /editions/              Home · School · Enterprise · Server (comparatif)
  /telecharger/           Choix de l'édition et de l'architecture (x86_64 / ARM64), checksum, prérequis
  /notes-de-version/      Notes de version (rédigées dans l'admin)
  /docs/                  ► MkDocs « Blue OS » (installation, utilisation…)

librairy.arrera-software.fr           (statique, port dev 8002)
  /                       ► MkDocs « Librairy » (ArreraTk, ArreraQT, Pycozmo…)
```

Un seul projet Django sert `arrera-software.fr` et `blue.arrera-software.fr`. Il choisit les routes selon l'hôte de la requête : le domaine en prod, le port en dev.

Les 3 docs sont des **projets MkDocs indépendants** : chacun a son dossier, son build, sa navigation et sa recherche. Elles ne se mélangent pas. Elles partagent seulement un thème commun (couleurs, polices, barre de navigation).

## Phase 1 — Design et maquettes

**Matière première** (à rassembler avant de dessiner) :

- [ ] Logos Arrera en bonne qualité (logiciels et logo principal). Le **WebP** convient. Logo principal attendu dans `backend/static/img/logo-arrera.webp` (barre + icône d'onglet).
- [ ] Visuels Blue OS : dépôts [`Arrera-Blue/asset`](https://github.com/Arrera-Blue/asset) (`svg/`, `icone/`, `baniere/`, `wallpaper/`), [`arrera-branding`](https://github.com/Arrera-Blue/arrera-branding) (dossier `editions/`) et [`arrera-wallpapers`](https://github.com/Arrera-Blue/arrera-wallpapers).
- [ ] Vrais textes du site actuel (présentations des logiciels, accroches), pour que les maquettes soient remplies de contenu réel et pas de faux texte.

**Maquettes nécessaires** (elles fixent le style, le reste en découle) :

- [ ] **Design system** (en cours, directement en code dans `backend/static/css/arrera.css`) :
  - [x] palette claire et sombre, qui suit le thème de l'ordinateur ; accent bleu `#0a4bf2` ;
  - [x] typographie (polices système : Adwaita Sans, Inter, SF Pro…), rayons, courbes d'animation M3 ;
  - [x] barre de navigation **noire dans les deux thèmes**, fine, avec la **barre commune BlueOS · Arrera · Librairie** et le **sélecteur FR/EN** ; menu repliable sur mobile ;
  - [x] boutons **M3 Expressive** (groupe de boutons : plein, tonal, contour ; morphing de forme ; bouton principal au bleu animé). Le style « Apple » a été essayé puis écarté ;
  - [x] **grille d'arrière-plan** reprise du site actuel, mais **destructible à la souris** (canvas, `static/js/grid.js`), qui se répare après 5 s ;
  - [x] pied de page ;
  - [ ] cartes, badges de version, ombres.
- [ ] **Accueil** :
  - [x] v1 d'après ta maquette : barre, hero (rectangle transparent, la grille passe au travers), 4 boutons (Télécharger BlueOS, Télécharger Hub, Assistants, Applications) ;
  - [ ] mise en avant de Blue OS et des assistants, derniers articles ;
  - [ ] vraies accroches (les textes actuels sont provisoires).
- [ ] **Fiche logiciel** : bouton de téléchargement qui détecte l'OS, autres plateformes, captures, notes de version.
- [ ] **Accueil Blue OS** :
  - [x] v1 d'après ta maquette : barre avec menu déroulant « éditions », hero, captures des bureaux, gros bouton « Télécharger » ;
  - [x] captures : il suffit de déposer les images dans `backend/static/img/blueos/bureaux/` (voir `LISEZMOI.txt`), clic pour agrandir ;
  - [ ] déposer les vraies captures ; éditions du menu à brancher sur le modèle `Edition` (écrites en dur pour l'instant).
- [ ] **Téléchargement Blue OS** : choix de l'édition et de l'architecture, checksum, prérequis.
- [ ] **Article** : mise en page de lecture (largeur de texte, code, images).
- [ ] Version **mobile** des pages ci-dessus.

**Pas besoin de maquette** (déduites du design system) :

- Catalogue logiciels, liste d'articles, comparatif des éditions (grilles de cartes / tableau).
- À propos, Contact, 404.
- Back office : thème de l'admin, on ajuste juste les couleurs.
- Les 3 docs MkDocs : thème Material avec nos couleurs et polices en CSS.

## Phase 2 — Infrastructure Podman

- [x] Arborescence du dépôt :
  ```
  backend/          Django
  frontend/         Îlots React (Vite)
  docs/
    theme/          Thème MkDocs commun (overrides, CSS, barre commune)
    logiciels/      MkDocs doc des logiciels
    blueos/         MkDocs doc Blue OS
    librairy/       MkDocs Librairy (projet existant réintégré)
  deploy/           Conteneur Librairy, Quadlet, scripts
  ```
- [x] `Containerfile` de l'app (Python 3.14 + Django 6.1.4 + Gunicorn). L'étape de build Vite (Node) sera ajoutée avec le front.
- [x] Docs : `logiciels` et `blueos` compilées dans l'image Django ; `librairy` dans son propre conteneur (fichiers statiques).
- [x] `compose.yaml` (podman-compose) : `db` (PostgreSQL), `site` et `blue` (même image Django), `librairy`. **Pas de reverse proxy**, ni en dev ni dans le compose. NPM Plus tourne déjà sur le serveur de prod, à part.
- [x] Image de base `python:3.14-slim`, avec Django en dernière version épinglée dans `requirements` ou `pyproject`.
- [x] **3 sites, 3 ports**, chacun servi directement, mêmes ports en dev et en prod :
  - `:8000` → conteneur `site` : Django (`ARRERA_SITE=main`) + admin + `/docs/` logiciels + `/media/` ;
  - `:8001` → conteneur `blue` : Django (`ARRERA_SITE=blue`) + `/docs/` Blue OS + `/media/` ;
  - `:8002` → conteneur `librairy` : MkDocs Librairy (fichiers statiques).
  - Docs servies par WhiteNoise et médias par Django : pas de serveur web séparé.
- [x] Fichiers statiques (CSS/JS) et docs MkDocs servis par Django avec **WhiteNoise**.
- [x] Adresses **paramétrées par variables d'environnement** (`SITE_URL`, `BLUE_URL`, `LIBRAIRY_URL`, `STORAGE_URL`), lues par Django et injectées dans les builds MkDocs (liens de la barre commune).
- [x] Modèles `.env.dev.example` et `.env.prod.example` (à copier en `.env`). En dev : `DEBUG=True` et pas d'indexation (`X-Robots-Tag: noindex`), au cas où le VPS serait accessible depuis Internet.
- [x] Accès au VPS de dev par **Tailscale** : les ports 8000 à 8002 sont liés à l'IP Tailscale (`BIND_ADDR` dans `.env`), rien n'est ouvert sur Internet.
- [ ] Production : unités **Quadlet** (systemd) sur AlmaLinux.

### Fonctionnement en prod

```
Internet ──► NPM Plus (déjà en place : 80/443, certificats)
              ├─ arrera-software.fr          ─► 127.0.0.1:8000  conteneur site  (Django) ─┐
              ├─ www.arrera-software.fr      ─► redirection 301 vers arrera-software.fr    ├─► PostgreSQL
              ├─ blue.arrera-software.fr     ─► 127.0.0.1:8001  conteneur blue  (Django) ─┘
              └─ librairy.arrera-software.fr ─► 127.0.0.1:8002  conteneur librairy (statique)

storage.arrera-software.fr  (autre VPS, inchangé) ◄── lu par Django pour lister les ISO
```

- [ ] DNS : enregistrements A/AAAA des trois domaines (+ `www`) vers l'IP du serveur, si ce n'est pas déjà fait.
- [ ] Dans NPM Plus : un « Proxy Host » par domaine vers le bon port, avec SSL, Force SSL et HTTP/2.
- [ ] Les ports 8000 à 8002 sont publiés sur `127.0.0.1` seulement (ou sur un réseau partagé avec NPM Plus, s'il tourne en conteneur).
- [x] Django derrière NPM Plus : `SECURE_PROXY_SSL_HEADER`, chaque processus n'accepte que son propre domaine.
- [ ] Vraie IP du client (en-tête `X-Forwarded-For` de NPM Plus) pour la limite de débit du formulaire de contact.
- [ ] Podman rootless : `loginctl enable-linger` pour que les services démarrent sans session ouverte.
- [ ] Déploiement : build des images (en dev ou par une GitHub Action) → push vers un registre (GHCR) → `pull` sur le serveur → `migrate` → redémarrage des services. À regrouper dans un script `deploy.sh`.
- [ ] Mises à jour automatiques des images avec `podman auto-update` (en option).
- [ ] Volumes persistants (BDD, médias).
- [ ] Sauvegardes quotidiennes (`pg_dump` + médias), copiées hors du serveur.
- [ ] Secrets via `.env` ou `podman secret` (clé Django, mot de passe BDD, token GitHub, SMTP).

## Phase 3 — Backend Django

- [x] Projet Django 6.1.4 : un seul `settings.py` piloté par `.env` (dev/prod), apps vides `core`, `software`, `blueos`, `blog`, `contact`.
- [x] Routage par hôte : `urls_site.py` et `urls_blue.py`, plus un helper pour construire des liens absolus d'un site à l'autre.
- [ ] **Traductions FR/EN** (en place pour l'accueil : `locale/en/`, `i18n_patterns`, `hreflang`, lien FR/EN qui garde la page courante) :
  - interface traduite avec l'i18n de Django (fichiers `.po`), URLs préfixées `/fr/` et `/en/` (`i18n_patterns`) ;
  - langue détectée à la première visite depuis le navigateur, puis mémorisée ;
  - contenus en base (articles, fiches logiciels, éditions Blue OS) traduisibles avec `django-modeltranslation` (un champ par langue dans l'admin) ;
  - SEO : balises `hreflang` et sitemap par langue.

### Logiciels

- [ ] App `software` : modèles `Software` (nom, slug, catégorie, dépôt GitHub, icône, description FR/EN, captures, mis en avant, lien vers la doc), `Release`, `Asset` (fichier, OS, architecture, taille).
- [ ] Synchro GitHub : commande `manage.py sync_releases` (timer systemd) et/ou webhook GitHub « release published ». Cache ETag, token pour ne pas dépasser la limite de requêtes.
- [ ] Règles de détection de l'OS d'un fichier (`.exe`/`.msi` → Windows, `.AppImage`/`.deb`/`.rpm` → Linux, `.dmg` → macOS).

### Blue OS

- [ ] App `blueos` : `Edition` (home, school, enterprise, server ; nom, description FR/EN, public visé, prérequis, ordre) et `Image` (édition, version/année, architecture, URL, taille, SHA256, date).
- [ ] **Synchro depuis `storage.arrera-software.fr`** : commande `manage.py sync_blueos`.
  - Lit `/blueos/x86_64/` et `/blueos/arm64/` ;
  - reconnaît les noms `arrera-blue-<édition>-<année>-<arch>.iso` ;
  - récupère la taille et la date par une requête `HEAD` ;
  - lit le SHA256 dans `SHA256SUMS` s'il existe ;
  - une édition inconnue est créée en brouillon dans l'admin.
- [ ] **Lien avec l'organisation GitHub [`Arrera-Blue`](https://github.com/Arrera-Blue)** :
  - « Code source » → l'organisation ; « Signaler un bug » → Issues de `arrera-release` (ou d'un dépôt dédié) ;
  - page « Composants » optionnelle : les briques maison (arrera-dock, arrera-top-bar, arrera-app-menu, arrera-spot, arrera-installer, Blue Hub, Package Manager…) avec un lien vers leur dépôt ;
- [ ] **Notes de version rédigées dans l'admin** : modèle `BlueRelease`.
  - Champs : version/année (ex. 2026), titre, date de sortie, notes en Markdown FR/EN, éditions concernées, statut (brouillon / publiée / LTS / fin de support).
  - Liée aux `Image` de la même année, synchronisées depuis le storage : la page de téléchargement affiche la version, sa date et un lien vers ses notes.
  - Pages publiques : `/notes-de-version/` (liste) et `/notes-de-version/<version>/`, sur `blue.arrera-software.fr`.
  - Même éditeur Markdown que les articles. Option : en publiant une note, créer automatiquement un brouillon d'article d'annonce.
  - Dans l'admin, alerte quand des ISO d'une nouvelle année arrivent sur le storage sans note de version.
- [ ] **À faire côté storage** (recommandé) :
  - [ ] Générer un `SHA256SUMS` dans chaque dossier (`sha256sum *.iso > SHA256SUMS`), indispensable pour que les utilisateurs vérifient l'ISO.
  - [ ] Activer `autoindex_format json;` (ou un `manifest.json`), plus fiable que lire la page HTML.
  - [ ] Optionnel : signature GPG (`SHA256SUMS.asc`).
- [ ] Téléchargement : lien direct vers le storage (le site n'héberge pas les ISO). Compteur de clics en option.
- [ ] Dossier `storage/software/` (vide pour l'instant) : on pourra plus tard y mettre un miroir des logiciels.

### Articles

- [ ] App `blog` : `Article` (titre, slug, résumé, image de couverture, contenu Markdown, tags, auteur, brouillon/publié, date de publication), en FR/EN.
- [ ] Rendu Markdown sécurisé (sanitization) avec coloration du code.
- [ ] Choisir sur quel site un article s'affiche (site principal, Blue OS, ou les deux) : les actus Blue OS apparaissent ainsi sur `blue.`.

### Contact (proposition)

- [ ] Formulaire : nom, e-mail, **type de demande** (question, partenariat, presse, autre), message, case de consentement RGPD.
- [ ] **Bug ou demande de fonctionnalité** : pas de mail, on redirige vers les Issues GitHub du bon logiciel (liste déroulante). Ça évite les bugs perdus dans la boîte mail.
- [ ] Messages **enregistrés en base** et consultables dans l'admin (statut : nouveau / traité), avec une **notification par e-mail** à `contact@arrera-software.fr`. Rien n'est perdu si le mail échoue.
- [ ] Anti-spam sans Google ni cookies :
  - **ALTCHA** (preuve de travail auto-hébergée, invisible, conforme RGPD) ;
  - champ piège (honeypot) ;
  - limite de débit par IP.
- [ ] Accusé de réception automatique à l'expéditeur (FR/EN).
- [ ] **Envoi via ton serveur mail** :
  - un compte dédié (ex. `noreply@arrera-software.fr`) avec son propre mot de passe, pour ne pas utiliser ta boîte perso ;
  - SMTP sur le port 587 en STARTTLS (ou 465 en TLS). Paramètres dans `.env` : `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD`, `DEFAULT_FROM_EMAIL` ;
  - vérifier que le serveur de prod peut joindre le serveur mail sur ce port (pare-feu des deux côtés) ;
  - vérifier SPF, DKIM et DMARC du domaine, pour que les accusés de réception n'arrivent pas en spam ;
  - le champ « Répondre à » de la notification = l'e-mail du visiteur, pour lui répondre en un clic ;
  - en dev : même serveur mail, avec des adresses de test créées pour l'occasion (pas de Mailpit). Sans `EMAIL_HOST`, les mails s'affichent dans les journaux.
- [ ] Envoi des mails en arrière-plan ou avec un délai d'attente court : si le serveur mail ne répond pas, le formulaire reste rapide et le message est quand même enregistré.
- [ ] RGPD : suppression automatique des messages après 12 mois (commande planifiée), mention d'information sous le formulaire.

### SEO

- [ ] `sitemap.xml` (par site et par langue), flux RSS, balises OpenGraph et Twitter, `hreflang`, URLs propres, redirections 301.

## Phase 4 — Front (templates + îlots React)

- [ ] Intégration de Vite dans Django (`django-vite`).
- [x] Design system en CSS (variables, thème clair/sombre selon `prefers-color-scheme`) : un seul fichier, `backend/static/css/arrera.css`, en CSS pur.
- [ ] Partager les jetons (couleurs, polices, rayons) avec le thème MkDocs.
- [ ] **Navigation entre les sites** (faite côté Django dans `templates/partials/navbar.html` ; reste à la mettre dans les 3 docs MkDocs) : une barre commune en haut de toutes les pages (site, Blue OS, les 3 docs), sur le principe de getfedora.org et de la barre globale d'Apple. Elle propose **Arrera Software · Blue OS · Librairy**, avec le site actif mis en évidence, et le **sélecteur FR/EN**.
  - Liens construits à partir de `SITE_URL`, `BLUE_URL` et `LIBRAIRY_URL`, donc justes en dev (ports) comme en prod (domaines).
  - En changeant de site, on garde la langue choisie.
  - Liens contextuels en plus : encart Blue OS sur l'accueil, « Documentation » sur les fiches logiciels, « Télécharger les logiciels Arrera » sur Blue OS.
- [ ] Templates (faits : `base`, `accueil`) : catalogue, fiche logiciel, accueil Blue OS, éditions, téléchargement Blue OS, articles, contact, pages simples.
- [ ] Îlots React prévus (React seulement là où l'interface a un état ; l'accueil n'en a pas besoin, sa grille et son menu sont en JavaScript pur) :
  - bouton de téléchargement qui détecte l'OS (logiciels) ;
  - sélecteur édition × architecture qui détecte ARM ou x86, avec copie du SHA256 (Blue OS) ;
  - galerie et carrousel de captures ;
  - recherche et filtres (logiciels, articles) ;
  - ~~bascule du thème~~ : pas pour l'instant, le thème suit celui de l'ordinateur ;
  - formulaire de contact (widget ALTCHA, validation en direct).
- [ ] Animations « expressives » discrètes (respect de `prefers-reduced-motion`). Faites sur l'accueil : grille, boutons, titre.
- [ ] Accessibilité (contraste, clavier) et performance (images `.webp`/`.avif`, lazy loading).

## Phase 5 — Back office

- [ ] Thème de l'admin (Unfold ou équivalent) aux couleurs Arrera.
- [ ] Éditeur Markdown avec aperçu en direct et upload d'images (glisser-déposer), avec onglets FR / EN.
- [ ] Brouillons, programmation de publication, bouton « voir sur le site ».
- [ ] Boutons « Synchroniser maintenant » (logiciels GitHub, ISO Blue OS).
- [ ] Boîte de réception des messages de contact.
- [ ] Sécurité : URL d'admin non standard, 2FA (django-otp), limite des tentatives de connexion.

## Phase 6 — Documentation (3 projets MkDocs)

- [x] **Thème commun** (`docs/theme/`) : surcharge de Material for MkDocs (`overrides/main.html`) avec la barre commune, la grille, les couleurs, les polices et le logo.
  - Une seule source : `backend/static/css/arrera-commun.css`, `js/grid.js` et `img/logo-arrera.webp` sont copiés dans le thème au build (`build-docs.sh`).
  - Liens de la barre : marqueurs `__ARRERA_…_URL__` remplacés au moment de servir la page (nginx `sub_filter` pour Librairy). La même image marche en dev et en prod.
  - [ ] Pour les docs servies par Django (logiciels, Blue OS) : trouver l'équivalent du `sub_filter` (WhiteNoise ne réécrit pas les fichiers).
- [ ] Material for MkDocs arrive en fin de vie le 5 mai 2027 : prévoir la migration vers son successeur avant cette date.
- [ ] **Traduction FR/EN** : plugin **`mkdocs-static-i18n`** pour les 3 projets. Un fichier par langue (`page.fr.md` / `page.en.md`), un sélecteur de langue dans l'en-tête, une recherche par langue.
- [x] **Librairy** (`docs/librairy/`) : réintégrer [`Arrera-Software/librairy-website`](https://github.com/Arrera-Software/librairy-website).
  - État actuel : Material for MkDocs (palette indigo), 4 pages (`index`, `arreratk`, `arreraqt`, `pycozmo`), `Containerfile` Python 3.14 → Nginx (déjà dans l'esprit du projet).
  - Importé par **simple copie** des fichiers (l'historique reste dans l'ancien dépôt).
  - [ ] Bilinguisme : aujourd'hui l'accueil empile FR puis EN sur la même page, et les pages de lib sont en anglais seulement. Il faut séparer en `index.fr.md` / `index.en.md` et traduire les pages de lib en FR, ou laisser le repli sur l'anglais.
  - [x] Corriger l'encart `> [!IMPORTANT]` d'`arreratk.md` : c'est la syntaxe GitHub, que MkDocs n'affiche pas comme une alerte. Le remplacer par `!!! warning` (extension `admonition`).
  - [x] Harmoniser le nom de Pycozmo : « Nexo PyCozmo » partout (comme le titre de la page).
  - [x] `mkdocstrings` n'est pas repris (il n'était pas utilisé) : soit on le retire, soit on s'en sert pour générer l'API depuis les docstrings.
  - [x] Non repris : `index.php` (ancienne page « En cours de développement »), le `Dockerfile` et `compile.sh` : le build passe dans [deploy/librairy/Containerfile](deploy/librairy/Containerfile).
  - [x] Sommaire d'Arrera Qt réparé (ancres au format GitHub) et lien vers un fichier source du dépôt Qt retiré.
  - Les URLs actuelles (`/arreratk/`, `/arreraqt/`, `/pycozmo/`) restent valides en français. Si le préfixe de langue change, prévoir des redirections.
- [ ] **Doc des logiciels** (`docs/logiciels/`) : SIX, Ryley, Copilote, puis Hub, Interface et Arrera Markdown. Reprendre le contenu actuel de `/docSix`, `/docRyley` et `/docCopilote` et le passer en Markdown.
- [ ] **Doc Blue OS** (`docs/blueos/`) : installation (clé USB, vérification du SHA256), différences entre éditions, premiers pas.
- [x] Build des 3 projets dans les images (`docs/build-docs.sh`).
- [ ] Liens croisés : fiche logiciel → sa doc ; page de téléchargement Blue OS → guide d'installation.

## Phase 7 — Migration et mise en ligne

- [ ] Importer le contenu du site actuel : 11 articles, textes des fiches logiciels et images `.webp`.
- [ ] Créer les redirections 301 (tableau « Anciennes URLs » en haut du fichier) et les tester une par une.
- [ ] Première synchro des releases GitHub et des ISO Blue OS.
- [ ] Traduire en anglais les pages principales (les articles peuvent suivre plus tard).
- [ ] Tests : modèles, synchros (réponses GitHub et storage simulées), pages principales, formulaire de contact.
- [ ] Recette mobile et desktop, Lighthouse.
- [ ] Quelques jours avant : baisser le TTL des DNS (ex. 300 s).
- [ ] Tester le serveur de prod **avant** la bascule, en pointant les domaines vers sa nouvelle IP dans le fichier `hosts` de ton poste.
- [ ] Bascule DNS, puis vérifier les certificats, les redirections 301 et les trois domaines.
- [ ] Google Search Console : envoyer les nouveaux sitemaps.
- [ ] Garder l'ancien site disponible quelques jours, au cas où il faudrait revenir en arrière.

# Documentation (MkDocs)

Trois projets MkDocs **indépendants** (navigation et recherche séparées) :

| Dossier | Servi sur (prod) | Dev |
|---|---|---|
| `logiciels/` | `arrera-software.fr/docs/` | `:8000/docs/` |
| `blueos/` | `blue.arrera-software.fr/docs/` | `:8001/docs/` |
| `librairy/` | `librairy.arrera-software.fr` | `:8002` |

`logiciels/` et `blueos/` sont compilés dans l'image Django et servis sous `/docs/` (WhiteNoise) ;
`librairy/` est compilé dans son propre conteneur (fichiers statiques).

Chaque projet contient son `mkdocs.yml`. Tant qu'il n'existe pas, une page « En construction » est servie.
Après une modification : `./arrera.sh docs`.

À venir (phase 6) : `theme/` commun (barre de navigation Arrera, couleurs), FR/EN via `mkdocs-static-i18n`,
import de `Arrera-Software/librairy-website` dans `librairy/`.

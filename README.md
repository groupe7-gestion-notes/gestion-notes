# gestion-notes

Petit outil en Python qui calcule les moyennes, les mentions et le classement d'une promotion à partir d'un fichier CSV.

C'est le dépôt de départ du TP final du cours « Versionning avec Git et GitHub » (Bachelor 3, KEYCE). Le code est volontairement simple : ce qui compte dans ce TP, c'est la façon dont votre équipe le fait évoluer avec Git et GitHub.

Site du projet : https://groupe7-gestion-notes.github.io/gestion-notes/

## Installation

Prérequis : Python 3.10 ou plus récent, et Git.

### Windows (Git Bash)

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -e ".[dev]"
```

### Windows (PowerShell)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
```

### Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

## Utilisation

```bash
python -m gestion_notes donnees/exemple.csv
python -m gestion_notes donnees/exemple.csv --tri nom
python -m gestion_notes donnees/exemple.csv --export classement.csv
python -m gestion_notes donnees/exemple.csv --json classement.json
```

Exemple de sortie avec `donnees/exemple.csv` :

```text
  1  Carine        17.00  Très bien   Admis
  2  Emmanuel      15.00  Bien        Admis
  3  Abena         13.00  Assez bien  Admis
  4  Bella         13.00  Assez bien  Admis
  5  Fanta         11.00  Passable    Admis
  6  Daouda         9.33  Ajourné     Ajourné

Moyenne de la promotion : 13.05
Médiane : 13.00
Écart : 7.67
Taux de réussite : 83%
```

Chaque ligne indique le rang, le nom, la moyenne, la mention et le verdict (admis à partir de 10 de moyenne). Les lignes suivantes donnent les statistiques de la promotion. En cas d'égalité de moyenne, les étudiants sont classés par ordre alphabétique.

### Options

| Option | Effet |
|---|---|
| `--tri moyenne` | classe par moyenne décroissante (valeur par défaut) |
| `--tri nom` | affiche les étudiants par ordre alphabétique |
| `--export FICHIER` | exporte le classement en CSV |
| `--json FICHIER` | exporte le classement en JSON |
| `-h`, `--help` | affiche l'aide |

## Format du fichier CSV

Une ligne par étudiant : le nom, puis ses notes sur 20, séparés par des points-virgules.

```text
# nom;notes sur 20
Abena;12;14;13
Bella;14;12,5;13
```

- le séparateur est le point-virgule `;` ;
- la virgule décimale est acceptée (`12,5`) ;
- les lignes vides et les lignes qui commencent par `#` sont ignorées ;
- un étudiant peut avoir autant de notes que nécessaire.

Le fichier `donnees/exemple.csv` sert de modèle.

## Tests

```bash
pytest
ruff check .
```

## Organisation du dépôt

| Dossier | Contenu |
|---|---|
| `gestion_notes/` | le code (notes, classement, statistiques, lecture et export CSV) |
| `tests/` | les tests pytest |
| `donnees/` | un fichier de notes d'exemple |
| `site/` | le modèle de la page GitHub Pages du projet |
| `outils/` | création des labels, milestones et issues ; génération du site |

## Pour l'équipe

1. Complétez `EQUIPE.md`.
2. Créez les labels, milestones et issues : `python outils/initialiser_github.py --repo <organisation>/<depot>`.
3. Lisez l'énoncé du TP : les règles de branches, de commits et de revue y sont décrites.

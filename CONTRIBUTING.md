# Contribuer à gestion-notes

## 1. Configuration (à faire une fois par membre)

```bash
git config user.name  "Prénom Nom"
git config user.email "adresse-associée-à-votre-compte-GitHub"   # indispensable : sinon vos commits ne comptent pas
git config core.hooksPath .githooks                               # active les hooks partagés
```

Vérifiez avec `git config --get core.hooksPath` (doit afficher `.githooks`).
Si vous travaillez à deux sur une même machine, ajoutez à la fin du message :
`Co-authored-by: Nom <email>`.

## 2. Branches (GitFlow)

| Branche | Rôle |
|---|---|
| `main` | versions publiées, protégée |
| `develop` | intégration, protégée |
| `feature/<n°>-<sujet>` ou `fix/<n°>-<sujet>` | une issue = une branche, créée depuis `develop` |
| `release/<version>` | préparation d'une version, depuis `develop` |
| `hotfix/<version>` | correctif en production, depuis `main`, reporté dans `develop` |

Jamais de commit direct ni de `git push --force` sur `main` ou `develop`.

## 3. Commits (Conventional Commits)

Format : `type(portée): description`, par exemple `feat(notes): moyenne pondérée`.
Types : `feat fix docs style refactor perf test build ci chore revert`.
Un commit = une modification logique. Le hook `commit-msg` et la CI vérifient le format.

## 4. Pull requests

1. Nettoyez la branche : `git rebase -i develop` (pas de « wip », pas de « correction typo »).
2. Ouvrez la PR vers `develop` avec `Closes #<numéro>` dans la description.
3. Une revue par un autre membre est obligatoire, avec de vrais commentaires.
4. La CI (`tests`, `commits`) doit être verte.
5. Si du code a été écrit avec une IA, indiquez-le dans la PR et soyez capable de l'expliquer.

## 5. Interdits

Aucun secret (`.env`, clés), aucun fichier généré, aucun fichier de plus de 5 Mo.

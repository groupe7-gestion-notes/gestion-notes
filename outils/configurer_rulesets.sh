#!/usr/bin/env bash
# Crée les rulesets de protection de main et develop.
# Usage : bash outils/configurer_rulesets.sh <organisation>/gestion-notes
# À lancer APRÈS la fusion de la PR de mise en place (les checks "tests" et "commits" doivent exister).
set -euo pipefail
repo="${1:?usage: configurer_rulesets.sh <organisation>/<depot>}"

for branche in main develop; do
  gh api -X POST "repos/$repo/rulesets" --input - <<JSON
{
  "name": "protection-$branche",
  "target": "branch",
  "enforcement": "active",
  "conditions": { "ref_name": { "include": ["refs/heads/$branche"], "exclude": [] } },
  "rules": [
    { "type": "deletion" },
    { "type": "non_fast_forward" },
    { "type": "pull_request", "parameters": {
        "required_approving_review_count": 1,
        "dismiss_stale_reviews_on_push": true,
        "require_code_owner_review": false,
        "require_last_push_approval": false,
        "required_review_thread_resolution": false } },
    { "type": "required_status_checks", "parameters": {
        "strict_required_status_checks_policy": false,
        "required_status_checks": [ { "context": "tests" }, { "context": "commits" } ] } }
  ]
}
JSON
  echo "✓ Ruleset créé pour $branche"
done

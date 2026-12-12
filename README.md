# QW02 - Pipeline DevSecOps minimal (rouge → vert)

**Branche :** B SECURE · **Niveau :** N1 · **Durée :** 2-3 h · **Matériel :** Mac + compte GitHub (gratuit)

## Mission
Une mini API Flask contient 4 failles volontaires. Tu branches un pipeline GitHub Actions qui **bloque** le code vulnérable, puis tu corriges jusqu'à ce que tout passe au vert. Le contraste rouge → vert est ta démonstration.

## Compétences visées
Shift-left · SAST, SCA, détection de secrets, scan d'image · quality gates · corriger une faille dans le code (pas seulement la détecter).

## Outils
| Contrôle | Outil | Ce qu'il trouve ici |
|---|---|---|
| Tests | pytest | Le test d'injection SQL échoue |
| SAST | Semgrep, Bandit | SQLi, `shell=True`, `debug=True` |
| SCA | pip-audit | CVE de Flask/Werkzeug 2.2.2 |
| Secrets | Gitleaks | Rien au départ : tu en ajoutes un faux |
| Image | Trivy | CVE de l'image `python:3.12` |

## Référentiels
OWASP Top 10 (A03 Injection, A06 Composants vulnérables) · OWASP DevSecOps Guideline · CWE-89, CWE-78 · NIST SSDF.

## Checklist
### Mise en place
- [ ] Créer un repo **public** GitHub `devsecops-pipeline-flask`
- [ ] Copier **le contenu** de ce dossier à la racine du repo (y compris `.github/`)
- [ ] En local : `python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt pytest`
- [ ] `pytest -q` → 1 test échoue (normal)
- [ ] Pousser → onglet **Actions** : pipeline **rouge** → capture d'écran `avant.png`

### Comprendre chaque échec
- [ ] Lire le rapport Semgrep : quelle règle, quelle ligne, quel CWE ?
- [ ] Lire le rapport Bandit : quels identifiants (B602, B201…) ?
- [ ] Lire pip-audit : quelles CVE, quelle version corrige ?
- [ ] Exploiter **en local** la SQLi : `curl "http://127.0.0.1:5000/users?name=' OR '1'='1"`

### Corriger (ton atout de dev)
- [ ] VULN 1 : requête paramétrée (`?`)
- [ ] VULN 2 : supprimer `shell=True`, passer une liste d'arguments, valider `host` (regex ou `ipaddress`)
- [ ] VULN 3 : `debug` piloté par variable d'environnement, désactivé par défaut
- [ ] VULN 4 : mettre Flask/Werkzeug à jour (dernières versions stables)
- [ ] Image : passer à `python:3.12-slim` (ou faire QW03 tout de suite)
- [ ] Pipeline **vert** → capture `apres.png`

### Prouver que le pipeline protège vraiment
- [ ] Sur une branche, ajouter un **faux** secret (ex. une chaîne au format clé AWS inventée) → Gitleaks bloque → supprimer la branche
- [ ] Ouvrir une PR qui réintroduit une SQLi → le pipeline bloque la PR
- [ ] Activer la protection de branche `main` : checks obligatoires

### Bonus (N2)
- [ ] Épingler chaque action GitHub par **SHA** de commit plutôt que par tag (protection supply chain)
- [ ] Exporter Semgrep en SARIF et l'afficher dans l'onglet *Security*
- [ ] Ajouter Dependabot

## Livrable portfolio
README du repo : schéma du pipeline, tableau « faille → outil qui la détecte → correctif », captures avant/après, temps d'exécution du pipeline.

**Ligne CV (après réalisation) :** *Pipeline DevSecOps GitHub Actions (Semgrep, Bandit, pip-audit, Gitleaks, Trivy) bloquant 4 classes de vulnérabilités, avec correctifs et protection de branche.*

## Questions d'entretien
- [ ] SAST, DAST, SCA : différences et limites ?
- [ ] Que faire d'un faux positif sans affaiblir le pipeline ?
- [ ] Pourquoi épingler une action par SHA ?

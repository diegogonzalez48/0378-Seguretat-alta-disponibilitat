# 0378 · Seguretat i alta disponibilitat (ASIX1)

**🌐 Web dels apunts: <https://diegogonzalez48.github.io/0378-Seguretat-alta-disponibilitat/>**

Apunts de teoria del mòdul **0378 (MP11) Seguretat i alta disponibilitat** del CFGS ASIX, perfil professional en
ciberseguretat, 1r curs, organitzats per resultats d'aprenentatge (RA1–RA7) i activitats (A1–A8), i aplicats a
un laboratori virtual aïllat (VirtualBox i Proxmox VE 9, OPNsense, WireGuard, FreeRADIUS, Squid, HAProxy i
keepalived).

| Activitat | Tema | RA |
| --- | --- | --- |
| [Laboratori i normes](docs/laboratori.md) | Topologia, compromís ètic i bones pràctiques | — |
| [A1](docs/a1-principis.md) | Principis, vulnerabilitats, enginyeria social i contrasenyes | RA1 |
| [A2](docs/a2-criptografia-copies.md) | Criptografia, signatura i còpies de seguretat | RA1, RA2 |
| [A3](docs/a3-seguretat-activa.md) | Programari maliciós, serveis i detecció (IDS) | RA2, RA1 |
| [A4](docs/a4-perimetre-vpn.md) | Perímetre, VPN i passarel·la amb RADIUS | RA3, RA1 |
| [A5](docs/a5-tallafocs.md) | Tallafocs de programari i de maquinari | RA4 |
| [A6](docs/a6-proxy.md) | Servidors proxy (Squid, proxy invers) | RA5 |
| [A7](docs/a7-alta-disponibilitat.md) | Alta disponibilitat i virtualització | RA6 |
| [A8](docs/a8-legislacio.md) | Legislació i normes de seguretat | RA7 |
| [Annex](docs/annex-historic.md) | De l'antic MP11 a 2026-27 | — |

## Web

El web es genera amb [Zensical](https://zensical.org/) (successor de Material for MkDocs, que llegeix el mateix
`mkdocs.yml`) i es publica a GitHub Pages automàticament amb cada `push` a `main`.

Per activar-ho la primera vegada: **Settings → Pages → Build and deployment → Source: GitHub Actions**.

## Treballar en local

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install --require-hashes -r requirements.txt
zensical serve          # http://127.0.0.1:8000
```

Les pàgines són fitxers Markdown a `docs/`; el menú es defineix a `mkdocs.yml`.

## Manteniment

El web és estàtic: el risc és a la cadena de construcció (Python, Zensical i les actions), no al servidor.
Aquest repositori comparteix la plantilla de manteniment amb MP07, MP08, MP14, C037, C038, 0374 i 0371.

| Component | Versió fixada | Fi de suport |
| --- | --- | --- |
| Zensical (generador) | 0.1.8 (beta, MIT) | sense data; manté `mkdocs.yml` |
| Python (CI) | 3.14 | 31/10/2030 |
| Runner de GitHub Actions | `ubuntu-26.04` | 29/05/2031 |
| Actions (checkout, setup-python, pages) | fixades per SHA | Node 24: 30/04/2028 |

**Automàtic**

- Dependabot obre cada dilluns una PR agrupada si hi ha versions noves (amb 7 dies d'espera).
- El workflow *Auditoria de seguretat* passa `pip-audit` (PyPI i OSV) a cada *push*, PR i l'1 de cada mes, i revisa els enllaços externs.
- Cal tenir actives les alertes de Dependabot i el *secret scanning* amb *push protection* a *Settings → Advanced Security*.

**Revisions manuals**: cada setembre, fusionar les PR pendents i revisar aquesta taula; abans de l'octubre de
2030, passar a Python 3.15; abans del maig de 2031, canviar el runner a la següent LTS d'Ubuntu.

### Actualitzar les dependències a mà

```bash
pip install pip-tools
pip-compile --generate-hashes --strip-extras --allow-unsafe -o requirements.txt requirements.in
pip-compile --generate-hashes --strip-extras --allow-unsafe -o .github/audit/requirements.txt .github/audit/requirements.in
```

Els dibuixos són a `docs/assets/images/` i es generen amb `python3 eines/dibuixos/genera.py` (només biblioteca estàndard). No es retoquen a mà.

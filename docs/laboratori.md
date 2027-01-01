# Laboratori i normes

Totes les pràctiques es fan en un **laboratori virtual aïllat**: màquines virtuals connectades per xarxes
internes que no tenen sortida cap a la xarxa del centre. Així pots provar atacs, tallafocs i caigudes de
servidors sense afectar ningú.

## 1. Topologia de referència

La topologia creix al llarg del curs. A partir de l'A4 és aquesta:

[![El tallafocs fw01 separa internet, la LAN i la DMZ; la DMZ no pot començar connexions cap a la LAN](assets/images/zones-perimetre.svg){ width="800" loading=lazy }](assets/images/zones-perimetre.svg)

??? note "El mateix esquema, amb tots els detalls"
    ```text
                     «Internet» simulada (xarxa interna WAN 10.0.0.0/24)
                            │                         │
                     client remot (10.0.0.50)    atacant Kali (10.0.0.66)
                            │
                    ┌───────┴────────┐
                    │  fw01          │  OPNsense 26.7 (o Ubuntu amb nftables)
                    │  WAN 10.0.0.2  │
                    └──┬──────────┬──┘
         LAN 192.168.10.0/24      DMZ 172.16.0.0/24
            │                        │
       pc01 Windows 11 (.20)    web01 Ubuntu 26.04 (.10)  ── web02 (.11) a l'A7
       srv01 Ubuntu (.10):      proxy01 Squid (.20)
       FreeRADIUS, Wazuh
    ```

| Xarxa interna | Ús |
| --- | --- |
| `wan` | Simula internet: client remot i atacant |
| `lan` | Equips i servidors interns de `empresa.lab` |
| `dmz` | Serveis publicats (web, proxy invers) |
| `sandbox` | Sense cap connexió: anàlisi de programari maliciós (A3) |

!!! tip "Adreces"
    Les adreces de la taula són una convenció dels apunts. Si treballes a Proxmox, el professorat t'assigna un
    rang propi perquè no xoquis amb els companys.

## 2. On treballes

| Entorn | Quan |
| --- | --- |
| **VirtualBox** a l'equip de l'aula (o a casa) | A1–A6: 3–5 MV petites amb xarxes internes |
| **Proxmox VE 9** (pve01), grup per alumne o parella | A4–A7: topologies més grans i el clúster de 3 nodes niuats de l'A7 |

Plantilles preparades: Ubuntu 26.04 (servidor i escriptori), Windows 11 Pro Edu, Windows Server 2025,
AlmaLinux 10, OPNsense 26.7 i Kali Linux (només eines d'auditoria, dins del laboratori).

## 3. Normes del laboratori

!!! danger "Compromís d'ús ètic"
    1. Les eines d'escaneig, d'anàlisi de trànsit i d'auditoria **només** s'apunten a les màquines del teu
       laboratori. Mai a la xarxa del centre, a internet ni a equips de companys sense permís.
    2. Les mostres de programari maliciós (a 1r, només el fitxer de prova EICAR i mostres inofensives) només
       s'obren a la MV `sandbox`, sense xarxa i amb una instantània prèvia.
    3. Cap contrasenya real ni cap dada personal a les captures ni als informes.
    4. Accedir sense autorització a un sistema o interceptar comunicacions pot ser delicte (Codi penal, arts.
       197 bis, 197 ter i 264). Ho veuràs a l'[A8](a8-legislacio.md) i a C038.

## 4. Bones pràctiques

- **Instantània abans de cada canvi** gran (tallafocs, VPN, clúster). Si et quedes fora de la màquina, tornes enrere.
- **Noms coherents**: el nom de la MV, el *hostname* i el de l'informe han de coincidir (`fw01`, `web01`…).
- **Registre de canvis de seguretat**: cada mesura que apliques, amb l'amenaça, el canvi, la comprovació i com
  desfer-la. És el mateix format que faràs servir a C037 a 2n.
- **Comprova sempre des de fora**: una regla de tallafocs es prova des d'una altra màquina, no des del mateix servidor.

## 5. Plantilla de l'informe

Cada pràctica es lliura amb la plantilla comuna: objectiu, topologia, procediment (pas, com, comprovació),
proves de seguretat, incidències, documentació consultada i declaració d'ús d'IA.

# 0378 · Seguretat i alta disponibilitat

Apunts de teoria del mòdul **0378 (MP11) Seguretat i alta disponibilitat** del CFGS
**Administració de Sistemes Informàtics en Xarxa (ASIX)**, perfil professional en ciberseguretat, 1r curs. Curs 2026-27.

!!! info "Què és aquest mòdul"
    A 0378 aprens a **protegir la informació i mantenir els serveis en marxa**: analitzar riscos, fer servir bé
    les contrasenyes i la criptografia, fer còpies que es puguin restaurar, detectar programari maliciós,
    connectar-te de manera segura des de fora, posar tallafocs i servidors intermediaris, i fer que un servei
    continuï funcionant quan cau un servidor. Tot es fa en un laboratori virtual aïllat. Els apunts
    s'organitzen per resultats d'aprenentatge (RA), sense unitats formatives.

| Camp | Valor |
| --- | --- |
| Durada | 55 h al centre (2 h/setmana, setmanes 1–28) + 33 h d'estada a l'empresa |
| Entorn | Laboratori virtual aïllat (VirtualBox i Proxmox VE 9): Ubuntu 26.04, Windows 11, Windows Server 2025, AlmaLinux 10, OPNsense 26.7, Kali Linux |
| Referència | RD 1629/2009 (títol ASIX) i currículum de Catalunya, perfil de ciberseguretat (promocions 2024-2026 i posteriors); LPI Security Essentials (020-100) com a nivell de referència |

## Resultats d'aprenentatge

| RA | Enunciat | Activitats | Pes |
| --- | --- | --- | --- |
| RA1 | Adopta pautes i pràctiques de tractament segur de la informació, reconeixent les vulnerabilitats d'un sistema informàtic i la necessitat d'assegurar-lo. | A1, A2 (i 1i a l'A3, 1h a l'A4) | 24 % |
| RA2 | Implanta mecanismes de seguretat activa, seleccionant i executant contramesures davant d'amenaces o atacs al sistema. | A3 (i 2f a l'A2) | 18 % |
| RA3 | Implanta tècniques segures d'accés remot a un sistema informàtic, interpretant i aplicant el pla de seguretat. | A4 | 13 % |
| RA4 | Implanta tallafocs per assegurar un sistema informàtic, analitzant les prestacions i controlant el trànsit cap a la xarxa interna. | A5 | 14 % |
| RA5 | Implanta servidors proxy, aplicant criteris de configuració que garanteixin el funcionament segur del servei. | A6 | 11 % |
| RA6 | Implanta solucions d'alta disponibilitat emprant tècniques de virtualització i configurant els entorns de prova. | A7 | 15 % |
| RA7 | Reconeix la legislació i normativa sobre seguretat i protecció de dades valorant-ne la seva importància. | A8 | 5 % |

## Activitats i calendari

| Setmanes | Activitat | RA | Hores |
| --- | --- | --- | --- |
| 1–3 | [A1 · Principis, vulnerabilitats, persones i contrasenyes](a1-principis.md) | RA1 | 6 |
| 4–7 | [A2 · Criptografia, signatura i còpies de seguretat](a2-criptografia-copies.md) | RA1, RA2 | 8 |
| 8–11 | [A3 · Programari maliciós, serveis i detecció](a3-seguretat-activa.md) (Pe1) | RA2, RA1 | 8 |
| 12–15 | [A4 · Perímetre i accés remot segur](a4-perimetre-vpn.md) | RA3, RA1 | 8 |
| 16–19 | [A5 · Tallafocs de programari i de maquinari](a5-tallafocs.md) | RA4 | 8 |
| 20–22 | [A6 · Servidors proxy](a6-proxy.md) (Pe2) | RA5 | 6 |
| 23–26 | [A7 · Alta disponibilitat i virtualització](a7-alta-disponibilitat.md) | RA6 | 8 |
| 27–28 | [A8 · Legislació i normes de seguretat](a8-legislacio.md) (Pe3) | RA7 | 3 |

!!! warning "Abans de la primera pràctica"
    Cal signar el **compromís d'ús ètic del laboratori**: les eines d'aquest mòdul només es fan servir a les
    màquines i xarxes del teu laboratori. Vegeu [Laboratori i normes](laboratori.md).

## Com s'avalua

Cada RA es qualifica de 0 a 10 i se supera amb un 5. Amb tots els RA superats:

**QMP = 0,9 · (0,24 · RA1 + 0,18 · RA2 + 0,13 · RA3 + 0,14 · RA4 + 0,11 · RA5 + 0,15 · RA6 + 0,05 · RA7) + 0,1 · Estada**

| Instrument | Què és | Quan |
| --- | --- | --- |
| **Pt1–Pt8** · Pràctiques amb informe tècnic i registre de canvis de seguretat | El pes més gran de cada RA (40–55 %) | A cada activitat |
| **Pe1–Pe3** · Proves individuals teoricopràctiques | 25–30 % del RA | Setmanes 11, 22 i 28 |
| **Q1–Q8** · Qüestionaris a Moodle | 5–20 % del RA | Al final de cada activitat |
| **G** · Graella d'observació | 10 % | A totes les sessions de laboratori |

Una mesura de seguretat sense la comprovació que demostra que funciona val, com a màxim, «regular». Escanejar o
atacar fora del laboratori, o executar mostres fora de la sandbox, comporta un 0 a la pràctica.

## Com fer servir aquests apunts

- **[Teoria del currículum](teoria/index.md)**: els continguts oficials del mòdul, amb els mateixos títols i la mateixa numeració, explicats de manera general. És la referència per estudiar i preparar les proves.
- **Guia del laboratori** (les pàgines A1, A2…): com es fa amb els equips de l'aula, activitat per activitat.

Cada pàgina de la guia segueix la mateixa estructura:

1. **Pràctiques de l'activitat**: què es fa al laboratori.
2. **Teoria**: conceptes, ordres i configuracions reals.
3. **Comprovació**: com demostres que funciona.
4. **Autoavaluació**: preguntes per preparar els qüestionaris.
5. **Criteris d'avaluació**: el text de cada criteri i l'apartat on es treballa. Els criteris marcats amb
   un asterisc (*) estan contextualitzats o afegits a la programació del mòdul.

!!! tip "Convencions"
    - Empresa fictícia `empresa.lab`, la mateixa de 0371 i de 2n.
    - El prompt `$` és un usuari normal, `#` és root i `PS>` és PowerShell (elevat quan cal).
    - Abans de cada canvi en una màquina virtual, fes una instantània.
    - L'ús d'IA generativa es permet per entendre ordres i errors, però s'ha de declarar a l'informe i cal
      verificar cada ordre abans d'executar-la.

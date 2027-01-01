# A7 · Alta disponibilitat i virtualització

> **RA6.** Implanta solucions d'alta disponibilitat emprant tècniques de virtualització i configurant els
> entorns de prova.

!!! abstract "A7 · Alta disponibilitat i virtualització (8 h, setmanes 23–26)"
    - **Pt7** Càlcul de disponibilitat, RTO i RPO; servei web redundant amb IP flotant (keepalived) i
      balancejador HAProxy; emmagatzematge redundant; clúster Proxmox de tres nodes amb HA i proves de caiguda.
    - **Q7** Qüestionari d'alta disponibilitat.

!!! example "El cas"
    La botiga en línia de `empresa.lab` factura cada hora. Si la web cau un matí, l'empresa perd vendes i
    clients. La direcció demana que la web aguanti la caiguda d'un servidor i que, si cal restaurar, no es
    perdi més d'una hora de comandes.

## 1. Conceptes i mètriques

| Mètrica | Què mesura |
| --- | --- |
| **Disponibilitat** | % del temps que el servei funciona: MTBF / (MTBF + MTTR) |
| **MTBF** | Temps mitjà entre fallades |
| **MTTR** | Temps mitjà per reparar |
| **RTO** | Temps màxim acceptable per tornar a tenir el servei |
| **RPO** | Quantitat màxima de dades que s'accepta perdre, en temps (p. ex. 1 h → còpia o rèplica cada hora) |
| **SLA** | Acord amb el client sobre aquests valors |

| Disponibilitat | Aturada màxima a l'any |
| --- | --- |
| 99 % («dos nous») | 3,65 dies |
| 99,9 % | 8,76 hores |
| 99,99 % | 52,6 minuts |
| 99,999 % | 5,26 minuts |

Cada nou més costa molt més: cal triar segons el que costa una hora d'aturada. La disponibilitat de diversos
elements **en sèrie** es multiplica (dos elements del 99 % → 98,01 %); **en paral·lel** (redundants), la
indisponibilitat es multiplica (dos del 99 % → 99,99 %).

L'alta disponibilitat forma part del **pla de continuïtat de negoci** i del **pla de contingència** (què es fa
quan passa): vegeu les guies d'INCIBE i el NIST SP 800-34.

## 2. Solucions de maquinari

| Element | Redundància |
| --- | --- |
| Alimentació | SAI, fonts redundants connectades a línies diferents, grup electrògen |
| Discos | RAID, discos en calent (*hot swap*) i de reserva (*hot spare*) |
| Xarxa | Dues targetes agregades (LACP), dos commutadors |
| Servidor | Un segon servidor, o un clúster |
| CPD | Un segon CPD o el núvol per a recuperació de desastres |

A 0371 vas muntar el SAI i el RAID per maquinari; aquí n'analitzes l'efecte en la disponibilitat.

## 3. Virtualització i alta disponibilitat

| Hipervisor | Tipus | Exemples |
| --- | --- | --- |
| Tipus 1 (sobre el maquinari) | Producció | Proxmox VE (KVM), VMware ESXi, Hyper-V, XCP-ng |
| Tipus 2 (sobre un SO) | Proves i escriptori | VirtualBox, VMware Workstation |
| Contenidors | Comparteixen el nucli | Docker, LXC |

La virtualització facilita l'alta disponibilitat: **instantànies** abans d'un canvi, **clonació** i plantilles,
**migració en viu** d'una MV a un altre node sense aturar-la, **reinici automàtic** en un altre node si cau el
servidor, i **entorns de prova** idèntics al de producció per simular caigudes sense risc.

## 4. Servidor redundant amb IP flotant (keepalived)

[![Quan cau el web de web01, web02 agafa l'adreça 172.16.0.100](assets/images/ip-flotant.svg){ width="800" loading=lazy }](assets/images/ip-flotant.svg)

Dos servidors web (web01 i web02) comparteixen una **IP virtual** (VIP). El protocol **VRRP** decideix quin la
té; si el principal cau, l'altre la pren en un o dos segons.

```text
# /etc/keepalived/keepalived.conf a web01 (a web02: state BACKUP, priority 100)
vrrp_script chk_nginx {
    script "/usr/bin/systemctl is-active --quiet nginx"
    interval 2
    fall 2
}
vrrp_instance WEB {
    state MASTER
    interface enp0s3
    virtual_router_id 51
    priority 150
    advert_int 1
    authentication { auth_type PASS  auth_pass ******** }
    virtual_ipaddress { 172.16.0.100/24 }
    track_script { chk_nginx }
}
```

```bash
$ ip -br a show enp0s3            # qui té la 172.16.0.100?
$ sudo systemctl stop nginx       # a web01: la VIP ha de passar a web02
$ while true; do curl -s http://172.16.0.100/ | grep -o 'web0[12]'; sleep 1; done
```

## 5. Balanceig de càrrega (HAProxy)

Un balancejador reparteix les peticions entre diversos servidors i deixa de fer servir el que no respon.

| Algorisme | Com reparteix |
| --- | --- |
| `roundrobin` | Per torns |
| `leastconn` | Al que té menys connexions |
| `source` | Sempre el mateix servidor per a la mateixa IP (sessions) |

```text
# /etc/haproxy/haproxy.cfg (HAProxy 3.4 LTS)
frontend web_in
    bind :80
    default_backend web_servers

backend web_servers
    balance roundrobin
    option httpchk GET /salut
    server web01 172.16.0.10:80 check
    server web02 172.16.0.11:80 check

frontend stats
    bind 192.168.10.30:8404
    stats enable
    stats uri /
```

```bash
$ sudo haproxy -c -f /etc/haproxy/haproxy.cfg && sudo systemctl reload haproxy
```

El balancejador també és un punt únic de fallada: en producció se'n posen dos amb keepalived.

## 6. Emmagatzematge redundant

| Solució | Protegeix de… | Notes |
| --- | --- | --- |
| RAID 1 / 5 / 6 / 10 | La fallada d'un o dos discos | **No és una còpia**: un esborrat o un ransomware es repliquen |
| **ZFS** (mirall, RAIDZ) | Discos i corrupció silenciosa (sumes de verificació) | Instantànies i replicació (`zfs send`) |
| NAS | — | Emmagatzematge compartit per fitxers (SMB, NFS) |
| SAN | — | Emmagatzematge compartit per blocs (iSCSI, Fibre Channel) |
| DRBD | La caiguda d'un servidor | Mirall d'un disc entre dos servidors per la xarxa |
| Ceph | La caiguda de nodes | Emmagatzematge distribuït del clúster (Proxmox) |

```bash
# RAID 1 per programari amb mdadm
# mdadm --create /dev/md0 --level=1 --raid-devices=2 /dev/sdb /dev/sdc
$ cat /proc/mdstat
# ZFS en mirall
# zpool create dades mirror /dev/sdd /dev/sde && zpool status dades
```

## 7. Clústers: Proxmox VE HA

Un **clúster** és un grup de servidors que treballen com un de sol.

- **Quòrum**: el clúster només actua si la majoria de nodes es veuen (per això 3 nodes, no 2). Evita que dues
  meitats aïllades arrenquin la mateixa MV alhora (*split brain*).
- **Fencing**: aïllar del tot un node que no respon abans d'arrencar-ne les MV en un altre.
- Programari: **Corosync** (comunicació i quòrum) i **Pacemaker** (recursos) a Linux; Proxmox VE té el seu gestor
  d'HA sobre Corosync.

```bash
pve1# pvecm create clusterlab
pve2# pvecm add 192.168.20.11
pve3# pvecm add 192.168.20.11
pve1# pvecm status                         # Quorate: Yes
pve1# ha-manager add vm:100 --state started
pve1# ha-manager status
```

Per a HA, la MV ha de tenir el disc en un emmagatzematge **compartit** (Ceph, NFS) o **replicat** entre nodes
(replicació ZFS de Proxmox, amb un RPO dels minuts entre rèpliques). Al laboratori, els tres nodes són MV
niuades dins del Proxmox docent.

## 8. Escalabilitat i solucions de futur

| Escalat | Com | Límit |
| --- | --- | --- |
| **Vertical** | Més CPU, RAM o disc al mateix servidor | El màxim del servidor; cal aturar-lo |
| **Horitzontal** | Més servidors darrere d'un balancejador | Cal que l'aplicació ho permeti (sessions, dades compartides) |
| **Núvol** | Instàncies sota demanda en diverses **zones de disponibilitat** | Cost variable, dependència del proveïdor |

## 9. Documentar una solució d'alta disponibilitat

Esquema (servidors, VIP, balancejador, emmagatzematge, punts únics de fallada que queden), RTO i RPO objectiu i
com es compleixen, procediment de proves de caiguda amb els temps mesurats, i què fer si falla (pla de
contingència).

## 10. Comprovació

**Pt7:** càlcul de la disponibilitat necessària i de la disponibilitat de la solució; keepalived amb la VIP que
canvia de servidor (temps de tall mesurat); HAProxy repartint entre web01 i web02 i retirant el que s'atura
(pàgina d'estadístiques); RAID 1 o ZFS amb un disc retirat i reconstruït; clúster Proxmox de 3 nodes amb una MV
en HA que torna a arrencar en un altre node quan n'apagues un (resum en anglès de la documentació de Proxmox HA);
esquema documentat d'un supòsit.

## Autoavaluació

??? question "Una empresa accepta perdre com a màxim 15 minuts de dades. Quin valor és aquest?"
    El RPO: obliga a fer còpies o rèpliques com a mínim cada 15 minuts.

??? question "Per què un clúster d'HA té com a mínim tres nodes?"
    Per tenir quòrum: si un node queda aïllat, els altres dos continuen sent majoria i s'evita el *split brain*.

??? question "Un RAID 1 substitueix les còpies de seguretat?"
    No. Protegeix de la fallada d'un disc, però un esborrat o un ransomware es repliquen als dos discos.

??? question "Quina diferència hi ha entre keepalived i HAProxy?"
    keepalived mou una IP entre servidors (actiu-passiu); HAProxy reparteix les peticions entre servidors actius.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 6a* Analitza supòsits i situacions en les quals cal implementar solucions d'alta disponibilitat, calculant la disponibilitat, el RTO i el RPO. | 1 |
| 6b Identifica solucions de maquinari per assegurar la continuïtat en el funcionament d'un sistema. | 2 |
| 6c Avalua les possibilitats de la virtualització de sistemes per implementar solucions d'alta disponibilitat. | 3, 7 |
| 6d Implanta un servidor redundant que garanteixi la continuïtat de serveis en casos de caiguda del servidor principal. | 4 |
| 6e Implanta un balanceig de càrrega a l'entrada de la xarxa interna. | 5 |
| 6f Implanta sistemes d'emmagatzematge redundant sobre servidors i dispositius específics. | 6 |
| 6g Avalua la utilitat dels sistemes de clústers per augmentar la fiabilitat i productivitat del sistema. | 7 |
| 6h Analitza solucions de futur per a un sistema amb demanda creixent. | 8 |
| 6i Esquematitza i documenta solucions per a diferents supòsits amb necessitats d'alta disponibilitat. | 9 |
| 6j* Interpreta documentació professional en llengua anglesa. | 7 |

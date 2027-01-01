# 4. Instal·lació i configuració de tallafocs

!!! abstract "Resultat d'aprenentatge"
    **RA4.** Implanta tallafocs per assegurar un sistema informàtic, analitzant les prestacions i controlant el trànsit cap a la xarxa interna.

    A la pràctica: [Guia del laboratori · A5](../a5-tallafocs.md).

## 4.1 Utilització de tallafocs

Un **tallafoc** controla el trànsit entre xarxes segons unes regles: per a cada paquet decideix si passa o no.

| Serveix per a | No serveix per a |
| --- | --- |
| Limitar quins serveis són accessibles | Aturar el que entra per un port permès |
| Separar zones | Protegir del trànsit que no hi passa (USB, xarxa interna) |
| Registrar connexions | Corregir una aplicació vulnerable |
| Frenar el moviment entre equips | Substituir les actualitzacions |

### Política per defecte

| Política | Regla | Conseqüència |
| --- | --- | --- |
| **Restrictiva** (recomanada) | Es prohibeix tot el que no s'ha permès | Si oblides una regla, alguna cosa no funciona i te n'assabentes |
| **Permissiva** | Es permet tot el que no s'ha prohibit | Si oblides una regla, queda oberta i **ningú se n'assabenta** |

## 4.2 Filtratge de paquets de dades

El tallafoc mira les capçaleres:

| Nivell | Camps |
| --- | --- |
| Enllaç (2) | MAC, VLAN |
| **Xarxa (3)** | IP d'origen i de destinació, protocol |
| **Transport (4)** | Ports, indicadors TCP |
| **Aplicació (7)** | Contingut: adreça web, ordre, usuari |

### Sense estat i amb estat

Un filtre **sense estat** mira cada paquet per separat. Per navegar, hauries de permetre les respostes de qualsevol servidor cap a qualsevol port alt: un forat enorme.

Un tallafoc **amb estat** recorda les connexions que s'han obert:

| Estat | Significat |
| --- | --- |
| `NEW` | Comença una connexió |
| `ESTABLISHED` | Forma part d'una que ja existeix |
| `RELATED` | N'és conseqüència (un error ICMP, dades d'FTP) |
| `INVALID` | No encaixa amb res: es descarta |

Així només es permeten les connexions **noves** que volem, i les respostes passen soles.

### Accions

| Acció | Què fa | Efecte a l'altra banda |
| --- | --- | --- |
| **Acceptar** | Passa | Connecta |
| **Descartar** (*drop*) | S'elimina en silenci | Espera fins que s'esgota el temps |
| **Rebutjar** (*reject*) | S'elimina i s'avisa | Error immediat |

Cap a Internet se sol descartar; a la xarxa interna, rebutjar facilita diagnosticar.

## 4.3 Tipus de tallafocs. Característiques. Funcions principals

### Segons el nivell

| Tipus | Mira | A favor | En contra |
| --- | --- | --- | --- |
| **Filtre de paquets** | IP i ports | Ràpid | No recorda connexions |
| **Amb estat** | Connexions | Equilibrat | No veu el contingut |
| **Proxy d'aplicació** | Contingut d'un protocol | Control fi | Lent, un per protocol |
| **Nova generació** (NGFW) | Aplicació, usuari, amenaces | Molt complet | Cost i complexitat |
| **WAF** | Peticions web | Protegeix aplicacions | Només HTTP |

### Segons on s'executa

| | Programari (a l'equip) | Maquinari (dedicat) |
| --- | --- | --- |
| Protegeix | Aquell equip | La xarxa que hi ha al darrere |
| Exemples | nftables, tallafoc de Windows | OPNsense en un equip dedicat, FortiGate, Cisco |
| A favor | Va amb el portàtil; sap quina aplicació és | Un sol lloc per gestionar |
| En contra | Si es compromet l'equip, es pot desactivar | No veu el trànsit entre equips de la mateixa xarxa |

Es fan servir **tots dos**.

### Funcions habituals

Filtratge, NAT, VPN, registre, detecció d'intrusions, límit d'ample de banda i alta disponibilitat.

**NAT** canvia adreces. Amaga la xarxa interna, però **no és un mecanisme de seguretat**: qui protegeix són les regles.

## 4.4 Instal·lació de tallafocs. Ubicació

| Ubicació | Protegeix |
| --- | --- |
| Entre Internet i l'organització | Tota la xarxa |
| Entre DMZ i interna | La xarxa interna d'un servidor públic compromès |
| Entre departaments o VLAN | Limita el moviment lateral |
| Davant dels servidors | Dades crítiques |
| A cada equip | L'última barrera |

### Passos d'una instal·lació

1. **Planificar**: zones, serveis, qui ha d'arribar on.
2. Instal·lar una versió amb suport i actualitzar-la.
3. **Assegurar-ne l'administració**: contrasenya nova, només des de la xarxa de gestió, HTTPS o SSH, MFA.
4. Configurar interfícies i adreces.
5. Política per defecte: denegar.
6. Regles, de la més específica a la més general.
7. Registres cap a un altre servidor.
8. **Provar**.
9. Desar una còpia de la configuració i documentar-la.

!!! warning "No et quedis fora"
    Abans d'aplicar regles a distància, prepara un accés alternatiu o una tasca que les desfaci sola al cap d'uns minuts.

## 4.5 Regles de filtratge de tallafocs

Una regla té **condicions** i una **acció**.

| Núm. | Origen | Destinació | Protocol i port | Acció | Motiu |
| --- | --- | --- | --- | --- | --- |
| 1 | Qualsevol | Qualsevol | Connexió establerta | Accepta | Respostes |
| 2 | Interna | DMZ web | TCP 443 | Accepta | Intranet |
| 3 | Internet | DMZ web | TCP 443 | Accepta | Web públic |
| 4 | Gestió | Tallafoc | TCP 22, 443 | Accepta | Administració |
| 5 | DMZ | Interna | Qualsevol | Descarta i registra | Contenció |
| 6 | Qualsevol | Qualsevol | Qualsevol | Descarta i registra | Per defecte |

### L'ordre importa

[![El paquet es compara amb cada regla per ordre; si cap no coincideix, es registra i es descarta](../assets/images/tallafocs-ordre.svg){ width="800" loading=lazy }](../assets/images/tallafocs-ordre.svg)

S'avaluen **de dalt a baix** i, a la majoria de tallafocs, s'aplica la **primera** que coincideix. Si la regla 6 fos la primera, no passaria cap paquet. Una regla que mai no s'arriba a avaluar perquè una d'anterior la tapa és una regla **ombrejada**.

### Bones pràctiques

- Àmbit petit: adreces i ports concrets, mai «qualsevol» per comoditat.
- Fer servir **àlies** (`servidors_web`) en lloc d'adreces repetides.
- Cada regla amb motiu, qui la va demanar i data.
- Regles temporals amb caducitat.
- Revisió periòdica: treure el que ja no es fa servir.
- Filtrar també **la sortida**: ajuda a detectar equips infectats.

### Exemple a Linux

```text title="nftables"
table inet filtre {
  chain entrada {
    type filter hook input priority 0; policy drop;
    ct state established,related accept
    ct state invalid drop
    iif "lo" accept
    ip saddr 192.168.10.0/24 tcp dport 22 accept
    tcp dport 443 accept
    ip protocol icmp accept
    meta l4proto ipv6-icmp accept
    limit rate 5/minute log prefix "descartat: "
  }
}
```

`limit` va **abans** de `log`: les instruccions s'executen d'esquerra a dreta, i a l'inrevés es registraria tot. La línia d'ICMPv6 és imprescindible: sense, IPv6 deixa de funcionar.

| Cadena | Trànsit |
| --- | --- |
| `input` | Cap al mateix equip |
| `output` | Que surt del mateix equip |
| `forward` | Que hi passa: el d'un tallafoc de xarxa |

## 4.6 Proves de funcionament. Sondeig

Una regla escrita no és una regla provada. Es comproven **tres coses**:

1. El que ha de passar, passa.
2. El que no ha de passar, no passa.
3. Queda registrat.

| Eina | Per a què |
| --- | --- |
| `ping`, `traceroute` | Arribar-hi, si ICMP és permès |
| `nc -zv` o `Test-NetConnection` | Provar un port |
| `nmap` | Sondejar tots els ports des de fora |
| `tcpdump`, Wireshark | Veure si el paquet arriba |

| Resultat de `nmap` | Interpretació |
| --- | --- |
| `open` | Passa i hi ha un servei |
| `closed` | Passa, però no hi ha servei |
| `filtered` | El tallafoc el descarta |

El sondeig es fa **des de cada zona**: des d'Internet, des de la DMZ i des de la interna es veuen coses diferents.

## 4.7 Registre d'esdeveniments d'un tallafocs

Un registre diu data, interfície, origen, destinació, ports, protocol i acció.

```text
2027-02-11 10:32:07 WAN  descartat TCP 203.0.113.50:51422 → 198.51.100.10:3389
```

*Algú d'Internet ha provat l'escriptori remot, i s'ha descartat.*

### Què s'hi busca

| Patró | Possible causa |
| --- | --- |
| Un origen, molts ports | Escaneig |
| Un equip **intern** descartat cap a moltes destinacions | Equip infectat |
| Trànsit legítim descartat | Falta una regla |
| Una regla que no coincideix mai | Sobra, o és ombrejada |

- No cal registrar-ho tot: el volum amaga el que importa.
- S'envien a un altre servidor, amb l'**hora sincronitzada**.
- Es conserven segons la política i la llei: una adreça IP pot ser una dada personal.

## Complements

### Diagnosticar un client que no connecta

De baix a dalt, sense saltar-se passos:

1. Té adreça i passarel·la?
2. Resol el nom?
3. Arriba a la passarel·la?
4. El port respon? (`nc`, `Test-NetConnection`)
5. Què diu el registre del tallafoc?
6. És el tallafoc de xarxa, el del servidor o el del mateix client?

Un error **immediat** indica un rebuig o un servei apagat; una **espera llarga**, que algú descarta els paquets.

**No es desactiva el tallafoc** per provar. S'afegeix una regla temporal, concreta i amb registre.

### Documentació

Esquema de zones, taula de regles amb el motiu, versió, com s'administra, còpies de la configuració i historial de canvis.

## Aprofundiment

### Un tallafoc de tres zones, provat de debò

Laboratori amb quatre màquines: Internet (`198.51.100.50`), DMZ (`172.16.0.10`), interna (`192.168.10.20`) i el tallafoc al mig, amb nftables:

```text
chain reenvia {
  type filter hook forward priority filter; policy drop;
  ct state established,related accept
  ct state invalid drop
  iifname "wan"  oifname "dmz"  tcp dport 443 accept
  iifname "lan0" oifname "dmz"  tcp dport { 22, 443 } accept
  iifname "lan0" oifname "wan"  tcp dport { 80, 443 } accept
  iifname "dmz"  oifname "lan0" reject with icmpx admin-prohibited
}
```

| Des de | Cap a | Resultat | Temps |
| --- | --- | --- | --- |
| Internet | Web públic, 443 | Connecta | 0,04 s |
| Interna | DMZ, 443 | Connecta | 0,01 s |
| Interna | DMZ, 3306 | No connecta | **3,02 s** |
| Interna | Internet, 80 | Connecta | 0,01 s |
| Interna | Internet, 4444 | No connecta | **3,02 s** |
| DMZ | Interna, 5432 | No connecta | **0,01 s** |
| DMZ | Internet, 80 | No connecta | 3,02 s |
| Internet | Interna, 445 | No connecta | 3,02 s |

Mireu la columna del temps. On s'ha posat `reject`, l'error és **immediat**; on s'ha **descartat**, el client espera fins que es cansa (aquí, tres segons). El temps d'espera ja diu quina acció hi ha al darrere.

La setena fila és una decisió: la DMZ **no pot sortir** a Internet. Si comprometen el web, no podrà baixar eines ni contactar amb ningú. A canvi, les actualitzacions han de venir per un proxy o un repositori intern.

### El que veu cada servidor

```text
El web de la DMZ:       connexió de 198.51.100.50      ← l'adreça real del visitant
El servidor d'Internet: connexió de 198.51.100.2       ← la del tallafoc, no la del PC
```

En publicar un servei es canvia la **destinació** (DNAT); en navegar, l'**origen** (SNAT o emmascarament). I la taula de connexions guarda les dues cares:

```text
src=192.168.10.20 dst=198.51.100.50 sport=49564 dport=80
src=198.51.100.50 dst=198.51.100.2  sport=80    dport=49564   ← la resposta que s'espera
```

És la **memòria** que fa que un tallafoc sigui «amb estat».

### Una regla ombrejada, enxampada

Es vol bloquejar un PC i s'afegeix la regla **al final**:

```text
iifname "lan0" oifname "dmz" tcp dport { 22, 443 } accept
…
ip saddr 192.168.10.20 counter packets 0 bytes 0 drop       ← zero paquets
```

El PC continua entrant. El comptador a **zero** delata que la regla no s'arriba a avaluar mai. Posada **abans** de la que permet, funciona. Revisar els comptadors un cop al mes és la manera més barata de trobar regles inútils.

### Regles a l'inrevés: de la necessitat a la regla

| Petició | Regla dolenta | Regla bona |
| --- | --- | --- |
| «El web necessita la base de dades» | DMZ → interna, tot | `web01` → `bd01`, TCP 5432 |
| «El proveïdor ha d'entrar» | Internet → servidor, 3389 | VPN del proveïdor → `srv-erp`, 443, fins al 30/06 |
| «No em funciona l'aplicació» | Permetre tot el PC | Mirar al registre **quin** port es descarta i obrir-lo |
| «Volem fer ping» | Permetre tot ICMP des d'arreu | *Echo* des de la xarxa de gestió |

Abans d'obrir res, tres preguntes: **qui**, **cap a on** i **fins quan**.

### No bloquejar ICMP a cegues

Bloquejar tot ICMP «per seguretat» trenca coses:

| Missatge | Si es bloqueja |
| --- | --- |
| *Destination unreachable / fragmentation needed* | Pàgines que es queden penjades, sobretot per VPN |
| *Time exceeded* | `traceroute` deixa de funcionar |
| ICMPv6 *neighbor discovery* | **IPv6 no funciona** |
| *Echo* | Més difícil diagnosticar |

Amb un tallafoc amb estat, els errors ICMP relacionats amb una connexió passen per `related`. L'*echo* es pot limitar en taxa.

### La matriu de proves

| Núm. | Des de | Prova | Esperat | Obtingut | Registre |
| --- | --- | --- | --- | --- | --- |
| P1 | Internet | `curl https://web` | 200 | | — |
| P2 | Internet | `nmap -p- adreça pública` | Només 443 | | Descarts |
| P3 | DMZ | `nc -zv 192.168.10.20 445` | Rebutjat | | Sí |
| P4 | Interna | `nc -zv 172.16.0.10 3306` | Descartat | | Sí |
| P5 | Convidats | `curl https://intranet` | Descartat | | Sí |
| P6 | Tallafoc | Reiniciar i repetir P1–P5 | Igual | | |

La **P6** s'oblida gairebé sempre: unes regles que es perden en reiniciar no són una configuració.

## Exercicis resolts

??? example "1. Ordenar regles"
    Ordena: a) denegar tot; b) permetre la interna cap a Internet, 443; c) denegar 192.168.10.66 cap a tot arreu; d) permetre connexions establertes.

    **d, c, b, a**. Primer les respostes, perquè són la majoria del trànsit; després l'excepció (més específica), el permís general i la regla final. Atenció: amb la *d* al davant, el PC .66 conserva les connexions que **ja tenia obertes**. Si està infectat, s'han d'esborrar també de la taula d'estats.

??? example "2. Quantes regles calen?"
    Amb un filtre **sense estat**, què cal per navegar per HTTPS? I amb estat?

    Sense estat, dues: sortida cap al port 443, i **entrada des del port 443 de qualsevol servidor cap als ports 1024–65535** interns. La segona permet que un atacant enviï trànsit des del port 443 a qualsevol servei intern en un port alt. Amb estat, una: sortida nova cap al 443. Les respostes ja hi van incloses.

??? example "3. Interpretar un registre"
    ```text
    03:12:01 LAN descartat TCP 192.168.10.37:50122 → 203.0.113.77:6667
    03:13:01 LAN descartat TCP 192.168.10.37:50140 → 203.0.113.77:6667
    03:14:01 LAN descartat TCP 192.168.10.37:50161 → 203.0.113.77:6667
    ```

    Una connexió **cada minut exacte**, de matinada, a la mateixa adreça i en un port que no és de navegació: és un programa, no una persona. Probablement programari maliciós que busca ordres. El filtratge de **sortida** l'ha frenat i l'ha descobert. S'aïlla el PC i s'investiga.

??? example "4. Escriure les regles d'un servidor"
    Un servidor web Linux: HTTPS per a tothom, SSH des de 192.168.99.0/24, i res més.

    ```text
    table inet filtre {
      chain entrada {
        type filter hook input priority filter; policy drop;
        ct state established,related accept
        ct state invalid drop
        iif "lo" accept
        meta l4proto { icmp, ipv6-icmp } accept
        tcp dport 443 accept
        ip saddr 192.168.99.0/24 tcp dport 22 accept
      }
    }
    ```

    Falta el port 80? Només si es vol redirigir a HTTPS. Es comprova amb `nft -c -f fitxer`, s'aplica amb una reversió programada i es fa permanent.

## Preguntes de repàs

??? question "Per què la política restrictiva és més segura?"
    Perquè un oblit deixa una cosa tancada, i es nota. Amb la permissiva, un oblit deixa una porta oberta i ningú no ho veu.

??? question "Què aporta un tallafoc amb estat per navegar?"
    Que les respostes passen perquè pertanyen a una connexió oberta des de dins, sense haver d'obrir ports d'entrada.

??? question "La regla que bloqueja un equip és la número 8, i la 3 permet tota la xarxa. Funciona?"
    No. S'aplica la primera que coincideix: la 3. La del bloqueig ha d'anar abans.

??? question "`nmap` diu que el port 3306 és `filtered`. Què vol dir?"
    Que un tallafoc descarta els paquets i no es pot saber si hi ha un servei.

??? question "Un PC intern intenta connectar amb centenars d'adreces d'Internet i es descarta. Què en penses?"
    Pot estar infectat. S'aïlla i s'investiga.

??? question "El tallafoc de xarxa protegeix un PC d'un altre PC de la mateixa xarxa?"
    No: aquell trànsit no hi passa. Cal el tallafoc de cada equip o segmentar.

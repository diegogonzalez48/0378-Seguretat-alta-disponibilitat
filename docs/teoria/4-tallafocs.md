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
    log prefix "descartat: " limit rate 5/minute
  }
}
```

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

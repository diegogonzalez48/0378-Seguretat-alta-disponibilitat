# A4 · Perímetre i accés remot segur

> **RA3.** Implanta tècniques segures d'accés remot a un sistema informàtic, interpretant i aplicant el pla de
> seguretat.
>
> **RA1** (criteri 1h). Reconeix la necessitat d'establir un pla integral de protecció perimètrica.

!!! abstract "A4 · Perímetre i accés remot segur (8 h, setmanes 12–15)"
    - **Pt4** Topologia LAN–DMZ–WAN, VPN d'accés remot amb WireGuard, comparació amb IPsec i túnels SSH, i
      passarel·la amb FreeRADIUS i MFA.
    - **Q4** Qüestionari de perímetre i VPN.

!!! example "El cas"
    Tres treballadors de `empresa.lab` treballen des de casa i han d'accedir al servidor de fitxers. L'empresa
    també vol publicar la web. Ara mateix el servidor de fitxers té el port obert a internet.

## 1. Adreçament mínim per al perímetre

Encara no has fet 0370 (2n), però per muntar un perímetre necessites quatre idees:

| Concepte | Exemple | Per a què |
| --- | --- | --- |
| Adreça i màscara | `192.168.10.20/24` | La màquina i la seva xarxa (els tres primers octets) |
| Adreces privades | `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16` | Xarxes internes; no s'encaminen per internet |
| Passarel·la | `192.168.10.1` | On s'envia el trànsit que no és de la mateixa xarxa: el tallafocs |
| DNS | `192.168.10.10` | Qui tradueix noms a adreces |

```bash
# Ubuntu: /etc/netplan/50-lab.yaml
network:
  version: 2
  ethernets:
    enp0s3:
      addresses: [192.168.10.20/24]
      routes: [{to: default, via: 192.168.10.1}]
      nameservers: {addresses: [192.168.10.10]}
$ sudo netplan apply && ip -br a && ip route
```

```bash
# fw01 (Ubuntu) com a encaminador entre xarxes
# sysctl -w net.ipv4.ip_forward=1
```

A VirtualBox, cada xarxa del laboratori és una **xarxa interna** amb un nom (`lan`, `dmz`, `wan`); a Proxmox, un
pont o una VLAN que t'assigna el professorat.

## 2. Zones i arquitectures perimetrals

| Zona | Confiança | Què hi va |
| --- | --- | --- |
| Internet (WAN) | Cap | Tot el que no controles |
| **DMZ** (zona desmilitaritzada) | Baixa | Serveis que s'han de veure des de fora: web, correu, proxy invers |
| LAN interna | Alta | Equips i servidors interns |
| Gestió | Molt alta | Accés d'administració als equips (a 0371 i 0374: la xarxa de l'IPMI) |

| Arquitectura | Com és | Valoració |
| --- | --- | --- |
| **Feble** (*screened subnet* amb un tallafocs de tres potes) | Un sol tallafocs amb tres interfícies: WAN, DMZ, LAN | Barata; si cau el tallafocs, cau tot |
| **Forta** (dos tallafocs) | Tallafocs exterior entre WAN i DMZ, tallafocs interior entre DMZ i LAN, de fabricants diferents | Un atacant n'ha de superar dos |

Regla d'or: **des de la DMZ no s'inicia mai una connexió cap a la LAN** (excepte la imprescindible i molt
concreta). Si comprometen la web, no han d'arribar al servidor de fitxers.

Un **pla integral de protecció perimètrica** combina tallafocs (A5), proxy (A6), VPN, IDS (A3) i monitoratge:
**defensa en profunditat**. El model **zero trust** va més enllà: no es confia en res pel sol fet d'estar
«dins», i cada accés s'autentica i s'autoritza.

## 3. Protocols segurs

| En lloc de… | Fes servir… | Port |
| --- | --- | --- |
| Telnet | SSH | 22/tcp |
| FTP | SFTP (sobre SSH) o FTPS | 22/tcp, 990/tcp |
| HTTP | HTTPS amb TLS 1.3 | 443/tcp |
| SNMPv1/v2c | SNMPv3 | 161/udp |
| DNS en clar | DNS sobre TLS o HTTPS | 853/tcp, 443/tcp |
| Servidor de fitxers obert a internet | VPN + servidor de fitxers només a la LAN | — |

## 4. Xarxes privades virtuals (VPN)

Una VPN crea un **túnel xifrat** a través d'una xarxa pública.

| Tipus | Exemple |
| --- | --- |
| D'accés remot | El portàtil d'un treballador a la xarxa de l'empresa |
| Entre seus (*site-to-site*) | Oficina de Terrassa amb l'oficina de Barcelona |

| Protocol | Nivell | Característiques |
| --- | --- | --- |
| **WireGuard** | Xarxa | Molt senzill, ràpid, criptografia moderna fixa (Curve25519, ChaCha20); claus públiques com SSH |
| **IPsec (IKEv2)** | Xarxa | Estàndard, interoperable amb tallafocs de maquinari i clients natius de Windows/macOS |
| **OpenVPN** / VPN SSL | Transport/aplicació (TLS) | Travessa gairebé qualsevol tallafocs (pot anar pel 443) |
| **Túnel SSH** | Aplicació | Per a un servei concret, sense instal·lar res més |

| VPN sobre internet | Línia dedicada |
| --- | --- |
| Barata, ràpida de posar en marxa | Cara, amb ample de banda i latència garantits |
| Depèn de la qualitat d'internet | No depèn d'internet |
| Xifratge obligatori | Privada, però no xifrada per defecte |

Les empreses grans combinen totes dues amb **SD-WAN**, i cada cop més substitueixen la VPN d'accés remot per
**ZTNA** (accés a aplicacions concretes, no a tota la xarxa).

### 4.1 WireGuard

```bash
# Al servidor VPN (fw01) i al client: claus
$ wg genkey | tee privada.key | wg pubkey > publica.key

# /etc/wireguard/wg0.conf al servidor
[Interface]
Address = 10.99.0.1/24
ListenPort = 51820
PrivateKey = ********

[Peer]                       # portàtil de l'Anna
PublicKey = <clau pública del client>
AllowedIPs = 10.99.0.2/32

# /etc/wireguard/wg0.conf al client
[Interface]
Address = 10.99.0.2/24
PrivateKey = ********

[Peer]
PublicKey = <clau pública del servidor>
Endpoint = 10.0.0.2:51820
AllowedIPs = 10.99.0.0/24, 192.168.10.0/24   # només el trànsit de l'empresa pel túnel

$ sudo wg-quick up wg0 && sudo wg show
```

### 4.2 Túnel SSH

```bash
# Accedir al port 445 del servidor de fitxers a través del bastió SSH
$ ssh -L 4450:192.168.10.10:445 anna@10.0.0.2
# Proxy SOCKS dinàmic per navegar com si fossis a l'empresa
$ ssh -D 1080 anna@10.0.0.2
```

## 5. Passarel·la d'accés i autenticació

La **passarel·la** (el servidor VPN o el bastió SSH) és l'únic punt d'entrada des de fora. Ha de verificar bé
qui entra.

| Protocol | Valoració |
| --- | --- |
| PAP | Envia la contrasenya en clar. Només dins d'un túnel TLS |
| CHAP / MS-CHAPv2 | Repte-resposta; MS-CHAPv2 sol ja no es considera segur |
| **EAP** (EAP-TLS, PEAP, EAP-TTLS) | Marc extensible: certificats o contrasenya dins de TLS |
| **MFA amb TOTP** | Segon factor imprescindible a qualsevol accés remot |

Un **servidor d'autenticació remot** centralitza les credencials perquè la passarel·la no les guardi:

| Servidor | Ús típic |
| --- | --- |
| **RADIUS** (FreeRADIUS, NPS de Windows) | VPN, Wi-Fi empresarial, 802.1X (1812/udp) |
| TACACS+ | Administració d'equips de xarxa (49/tcp) |
| LDAP / Active Directory | Directori d'usuaris (0374, 2n); RADIUS hi pot consultar |

```text
# /etc/freeradius/3.0/clients.conf  — qui pot preguntar al servidor
client fw01 {
    ipaddr = 192.168.10.1
    secret = ********
}

# /etc/freeradius/3.0/mods-config/files/authorize — usuari de prova
anna  Cleartext-Password := "********"

$ radtest anna ******** 127.0.0.1 0 ********      # Access-Accept?
```

OpenVPN, strongSwan i OPNsense poden autenticar contra RADIUS; el segon factor TOTP s'hi afegeix amb un mòdul
(p. ex. `pam_google_authenticator` darrere de FreeRADIUS) o amb el servidor TOTP integrat d'OPNsense.

## 6. Comprovació

**Pt4:** diagrama de la topologia amb zones i adreces; taula de protocols segurs que farà servir l'empresa;
client remot que arriba al servidor de la LAN només amb el túnel WireGuard actiu (`wg show`, ping abans i
després); túnel SSH cap a un servei intern; FreeRADIUS amb `radtest` acceptant i rebutjant usuaris, i
passarel·la que l'utilitza amb MFA.

## Autoavaluació

??? question "Per què els serveis publicats van a la DMZ i no a la LAN?"
    Perquè si un atacant compromet el servei publicat, el tallafocs encara li impedeix arribar a la xarxa interna.

??? question "Quan triaries un túnel SSH en lloc d'una VPN?"
    Per accedir puntualment a un servei concret sense desplegar un servei de VPN.

??? question "Què aporta un servidor RADIUS a la passarel·la?"
    Centralitza la verificació de les credencials: la passarel·la no guarda contrasenyes i es poden aplicar les
    mateixes polítiques (MFA, bloqueigs) a tots els accessos.

??? question "Què vol dir AllowedIPs al client WireGuard?"
    Quines destinacions s'envien pel túnel: si només hi poses les xarxes de l'empresa, la resta de trànsit
    surt directament a internet.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 3a Descriu escenaris típics de sistemes amb connexió a xarxes públiques en els quals cal fortificar la xarxa. | 2 |
| 3b Classifica les zones de risc d'un sistema, segons criteris de seguretat perimètrica. | 2 |
| 3c Identifica els protocols segurs de comunicació i els seus àmbits d'utilització. | 3 |
| 3d* Configura xarxes privades virtuals mitjançant protocols segurs a diferents nivells (WireGuard, IPsec, OpenVPN, SSH). | 4 |
| 3e Implanta un servidor com a passarel·la d'accés a la xarxa interna des d'ubicacions remotes. | 4.1, 5 |
| 3f* Identifica i configura possibles mètodes d'autenticació en l'accés d'usuaris remots a través de la passarel·la, inclosa l'autenticació multifactor. | 5 |
| 3g Instal·la, configura i integra en la passarel·la un servidor remot d'autenticació. | 5 |
| 1h Reconeix la necessitat d'establir un pla integral de protecció perimètrica. | 2 |

# A5 · Tallafocs de programari i de maquinari

> **RA4.** Implanta tallafocs per assegurar un sistema informàtic, analitzant les prestacions i controlant el
> trànsit cap a la xarxa interna.

!!! abstract "A5 · Tallafocs de programari i de maquinari (8 h, setmanes 16–19)"
    - **Pt5** Tallafocs de host (nftables i Tallafocs de Windows Defender) i OPNsense de tres potes a partir de
      la llista de regles de l'empresa, comprovats des de fora, amb els registres i la resolució d'avaries.
    - **Q5** Qüestionari de tallafocs.

!!! example "La llista de regles de `empresa.lab`"
    1. Des d'internet només s'arriba a la web de la DMZ (443/tcp) i a la VPN (51820/udp).
    2. La LAN pot navegar (80, 443) i consultar el DNS intern; res més cap a fora.
    3. La DMZ no pot iniciar connexions cap a la LAN.
    4. L'administració per SSH dels servidors només es fa des de la LAN.
    5. Tot el que no està permès, es denega i es registra.

## 1. Tipus de tallafocs

| Tipus | Decideix segons… | Exemple |
| --- | --- | --- |
| Filtre de paquets **sense estat** | Cada paquet per separat (adreces, ports) | ACL d'un encaminador (0370) |
| Filtre **amb estat** (*stateful*) | Sap si un paquet és d'una connexió ja establerta | nftables, OPNsense, Tallafocs de Windows |
| Passarel·la d'aplicació (proxy) | El contingut del protocol (URL, ordres) | Squid (A6) |
| **NGFW** (nova generació) | Aplicació, usuari, IPS, inspecció TLS | OPNsense amb Suricata, Fortinet, Palo Alto |
| **WAF** | Atacs web (injecció SQL, XSS) | ModSecurity/Coraza (C037) |

Segons on és: **personal o de host** (protegeix un equip), **de xarxa o perimetral** (protegeix una xarxa) i
**al núvol** (grups de seguretat d'AWS o Azure).

## 2. Nivells de filtratge

| Nivell | Camps que mira |
| --- | --- |
| Enllaç (2) | Adreces MAC, VLAN |
| Xarxa (3) | Adreces IP origen i destinació, protocol |
| Transport (4) | Ports TCP/UDP, indicadors (SYN), estat de la connexió |
| Aplicació (7) | URL, noms de domini, ordres, contingut |

## 3. On es posa

- **Política per defecte: denegar**. Només s'obre el que la llista permet.
- Tallafocs de host **a tots els servidors**, encara que hi hagi tallafocs perimetral (defensa en profunditat).
- Tallafocs perimetral de **tres potes** (WAN–DMZ–LAN) o dos tallafocs (A4).
- Les regles s'avaluen **per ordre**: la primera que coincideix decideix.

## 4. nftables a Linux

`nftables` substitueix `iptables` (que encara existeix com a capa de compatibilitat). `ufw` i `firewalld` són
interfícies més senzilles a sobre.

```text
# /etc/nftables.conf a web01 (DMZ)
table inet filter {
  chain input {
    type filter hook input priority 0; policy drop;
    ct state established,related accept
    ct state invalid drop
    iif lo accept
    tcp dport 443 accept                                  # regla 1
    ip saddr 192.168.10.0/24 tcp dport 22 accept          # regla 4
    icmp type echo-request limit rate 5/second accept
    log prefix "nft-drop: " counter drop                  # regla 5
  }
  chain forward { type filter hook forward priority 0; policy drop; }
  chain output  { type filter hook output priority 0; policy accept; }
}
```

```bash
$ sudo nft -c -f /etc/nftables.conf      # comprova la sintaxi abans d'aplicar
$ sudo systemctl enable --now nftables
$ sudo nft list ruleset
$ journalctl -k | grep nft-drop          # paquets denegats
```

```bash
# El mateix amb ufw
$ sudo ufw default deny incoming && sudo ufw allow 443/tcp
$ sudo ufw allow from 192.168.10.0/24 to any port 22 proto tcp
$ sudo ufw logging on && sudo ufw enable && sudo ufw status numbered
```

!!! warning "No et tanquis fora"
    Treballant per SSH, permet primer el 22 des de la teva xarxa i després canvia la política a `drop`. Fes una
    instantània abans.

## 5. Tallafocs de Windows Defender

Tres perfils (domini, privat, públic) i regles d'entrada i de sortida.

```powershell
PS> Get-NetFirewallProfile | Select-Object Name, Enabled, DefaultInboundAction
PS> New-NetFirewallRule -DisplayName "RDP des de la LAN" -Direction Inbound -Protocol TCP `
      -LocalPort 3389 -RemoteAddress 192.168.10.0/24 -Action Allow
PS> Set-NetFirewallProfile -All -LogBlocked True -LogFileName "%systemroot%\system32\LogFiles\Firewall\pfirewall.log"
PS> Test-NetConnection 192.168.10.10 -Port 445
```

## 6. OPNsense

Distribució de tallafocs lliure basada en FreeBSD, amb interfície web. Al laboratori fa de `fw01`.

| Concepte | On | Què és |
| --- | --- | --- |
| Interfícies | Interfaces → Assignments | WAN, LAN, DMZ (OPT1) |
| Àlies | Firewall → Aliases | Noms per a grups d'adreces o ports (`SERVIDORS_DMZ`, `PORTS_WEB`) |
| Regles | Firewall → Rules → *interfície* | S'apliquen al trànsit que **entra** per aquella interfície |
| NAT de port | Firewall → NAT → Port Forward | Publica `WAN:443` cap a `web01:443` (i en crea la regla) |
| Registre en directe | Firewall → Log Files → Live View | Què s'accepta i què es bloqueja, i per quina regla |

Regla 3 a la interfície DMZ: *Block · origen DMZ net · destinació LAN net*, **per sobre** de la regla que permet
la sortida a internet.

## 7. Proves i sondeig

Les regles es proven **des de l'altra banda** del tallafocs:

```bash
kali$ nmap -Pn -p 22,80,443,445,51820 10.0.0.2          # des de la WAN: només 443 (i 51820/udp amb -sU)
web01$ nc -vz 192.168.10.10 445                          # des de la DMZ cap a la LAN: ha de fallar
pc01 PS> Test-NetConnection www.example.com -Port 443   # des de la LAN: ha de funcionar
```

## 8. Diagnòstic de problemes de connectivitat

1. **Funciona sense el tallafocs?** Si no, el problema és una altra cosa (adreça, passarel·la, DNS, servei aturat).
2. **Mira el registre**: quina regla ha bloquejat el paquet (`journalctl -k`, Live View, `pfirewall.log`).
3. **Ordre de les regles**: una regla de bloqueig general pot estar per sobre de la que permet.
4. **Direcció i interfície**: a OPNsense, la regla va a la interfície per on *entra* el trànsit.
5. **Retorn**: amb tallafocs sense estat, cal permetre també la resposta.
6. **Tallafocs del host destinació**: potser el perimetral deixa passar i el de Windows bloqueja.

## 9. Tallafocs de maquinari

Un tallafocs de maquinari és un equip dedicat (Cisco ASA o Firepower, Fortinet, Netgate amb pfSense, un equip
amb OPNsense) amb processadors optimitzats i més ports. El laboratori té un **Cisco ASA 5508-X** com a
demostració: mateixos conceptes (zones amb nivells de seguretat, ACL, NAT), una altra sintaxi.

| Programari | Maquinari |
| --- | --- |
| Barat, flexible, fàcil de provar en MV | Més rendiment i ports, suport del fabricant |
| Depèn del sistema on s'executa | Llicències i subscripcions (IPS, filtratge) |

## 10. Documentació

La documentació del tallafocs inclou: diagrama de zones, taula de regles (número, interfície, origen,
destinació, port, acció, justificació, regla de la llista que compleix), àlies, còpia de la configuració
(OPNsense: System → Configuration → Backups) i el registre de canvis de seguretat.

## 11. Comprovació

**Pt5:** taula de regles justificada amb la llista de l'empresa; `nftables.conf` de web01 i regles del Tallafocs
de Windows a pc01; OPNsense de tres potes amb àlies, regles i NAT de port; matriu de proves (des de WAN, DMZ i
LAN, què ha de passar i què passa) amb les sortides de Nmap i nc; captura del registre amb un paquet denegat;
resolució de les dues avaries preparades pel professorat explicant la causa.

## Autoavaluació

??? question "Per què la política per defecte ha de ser denegar?"
    Perquè així només passa el que has permès explícitament; un servei oblidat no queda exposat.

??? question "Què aporta un tallafocs amb estat respecte a un sense estat?"
    Accepta automàticament les respostes de connexions iniciades des de dins sense obrir ports de tornada.

??? question "Una regla de bloqueig no funciona a OPNsense. Què revises primer?"
    Que sigui a la interfície per on entra el trànsit i que no hi hagi una regla de permís per sobre.

??? question "Per què cal un tallafocs de host si ja hi ha un tallafocs perimetral?"
    Per defensa en profunditat: protegeix el servidor dels altres equips de la seva mateixa xarxa i si el
    perimetral falla o es configura malament.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 4a Descriu les característiques, tipus i funcions dels tallafocs. | 1 |
| 4b Classifica els nivells en els quals es realitza el filtratge de trànsit. | 2 |
| 4c Planifica la instal·lació de tallafocs per limitar els accessos a determinades zones de la xarxa. | 3, 6 |
| 4d Configura filtres en un tallafocs a partir d'un llistat de regles de filtratge. | 4–6 |
| 4e Revisa els registres d'esdeveniments del tallafocs, per verificar que les regles s'apliquen correctament. | 4, 6, 8 |
| 4f Prova diferents opcions per implementar tallafocs, tant de programari com de maquinari. | 4–6, 9 |
| 4g Diagnostica problemes de connectivitat en els clients provocats pels tallafocs. | 7, 8 |
| 4h Elabora documentació relativa a la instal·lació, configuració i ús del tallafocs. | 10 |

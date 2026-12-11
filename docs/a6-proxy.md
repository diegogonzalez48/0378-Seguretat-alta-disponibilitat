# A6 · Servidors proxy

> **RA5.** Implanta servidors proxy, aplicant criteris de configuració que garanteixin el funcionament segur
> del servei.

!!! abstract "A6 · Servidors proxy (6 h, setmanes 20–22)"
    - **Pt6** Squid com a proxy-cau amb autenticació i filtres, en mode explícit i transparent, amb monitoratge
      gràfic, i Nginx o HAProxy com a proxy invers davant de la web de la DMZ.
    - **Q6** Qüestionari de servidors proxy.
    - **Pe2** Prova individual del RA3, el RA4 i el RA5 (setmana 22).

!!! example "El cas"
    `empresa.lab` vol que els equips de la LAN surtin a internet a través d'un intermediari que identifiqui
    l'usuari, bloquegi webs de risc i guardi en memòria cau les actualitzacions. A més, vol amagar el servidor
    web de la DMZ darrere d'un intermediari que faci el TLS.

## 1. Tipus de proxy

| Tipus | On és | Per a qui treballa |
| --- | --- | --- |
| **Directe** (*forward*) explícit | Entre la LAN i internet; el client el té configurat | Els usuaris interns |
| **Transparent** | Igual, però el tallafocs hi redirigeix el trànsit sense configurar el client | Els usuaris interns |
| **Invers** (*reverse*) | Davant dels servidors publicats | Els servidors (amaga, reparteix, termina TLS) |
| SOCKS | Proxy genèric de connexions TCP/UDP (p. ex. `ssh -D`) | Aplicacions concretes |

Funcions: **memòria cau** (estalvi d'ample de banda), **control d'accés** i filtratge, **registre** de
qui accedeix a què, **anonimat** de la xarxa interna i, l'invers, **balanceig** i **terminació TLS**.

!!! warning "Proxy transparent i HTTPS"
    En mode transparent, Squid veu el nom del lloc (SNI) però no el contingut xifrat. Per veure'l caldria
    desxifrar el TLS (*SSL bump*) amb una CA instal·lada als clients: té implicacions legals i de privadesa que
    s'han d'informar als treballadors. Al laboratori es filtra per domini, sense desxifrar.

## 2. Squid com a proxy-cau

```bash
$ sudo apt install squid             # Squid 7 a Ubuntu 26.04
$ sudo cp /etc/squid/squid.conf /etc/squid/squid.conf.orig
```

```text
# /etc/squid/squid.conf (mínim)
http_port 3128
acl lan src 192.168.10.0/24
acl SSL_ports port 443
acl Safe_ports port 80 443
http_access deny !Safe_ports
http_access deny CONNECT !SSL_ports
http_access allow lan
http_access deny all

cache_mem 256 MB
cache_dir ufs /var/spool/squid 2000 16 256      # 2 GB de memòria cau en disc
maximum_object_size 512 MB                       # perquè hi càpiguen actualitzacions
access_log /var/log/squid/access.log squid
```

```bash
$ sudo squid -k parse && sudo systemctl restart squid
$ curl -x http://192.168.10.20:3128 -I http://deb.debian.org/   # TCP_MISS i, la segona vegada, TCP_HIT
$ sudo tail -f /var/log/squid/access.log
```

## 3. Clients

| Mètode | Com |
| --- | --- |
| Manual | Navegador o sistema: proxy `192.168.10.20`, port `3128` |
| Per directiva | GPO a Windows (0374, 2n) |
| Fitxer **PAC** | JavaScript que diu quin proxy fer servir per a cada URL |
| WPAD | El client troba el PAC automàticament per DHCP o DNS (comprova que no l'anunciï ningú més) |

```javascript
// proxy.pac
function FindProxyForURL(url, host) {
  if (dnsDomainIs(host, ".empresa.lab")) return "DIRECT";
  return "PROXY 192.168.10.20:3128; DIRECT";
}
```

## 4. Filtres

```text
acl bloquejats dstdomain "/etc/squid/bloquejats.txt"   # .apostes.example, .torrents.example
acl horari_laboral time MTWHF 08:00-18:00
acl xarxes_socials dstdomain .tiktok.com .instagram.com
http_access deny bloquejats
http_access deny xarxes_socials horari_laboral
```

L'ordre importa: Squid aplica la primera regla `http_access` que coincideix. Per a llistes per categories es fa
servir **ufdbGuard** o llistes de blocatge públiques; el **filtratge DNS** (p. ex. un resolutor que bloqueja
dominis maliciosos) n'és una alternativa més lleugera.

## 5. Autenticació

```bash
$ sudo apt install apache2-utils
$ sudo htpasswd -c /etc/squid/passwd anna
```

```text
auth_param basic program /usr/lib/squid/basic_ncsa_auth /etc/squid/passwd
auth_param basic realm Proxy empresa.lab
acl autenticats proxy_auth REQUIRED
http_access allow lan autenticats
```

| Mètode | Notes |
| --- | --- |
| Bàsic (fitxer) | Senzill; la contrasenya viatja en base64: només dins de la LAN |
| **LDAP / Active Directory** | `basic_ldap_auth`; els mateixos usuaris del domini |
| Kerberos (*negotiate*) | Inici de sessió únic en un domini; a 2n |

L'autenticació **no funciona en mode transparent**: el client no sap que hi ha un proxy i no envia credencials.

## 6. Mode transparent

```text
# squid.conf
http_port 3129 intercept
```

```text
# fw01 (nftables): redirigeix el web de la LAN cap a Squid
table ip nat {
  chain prerouting {
    type nat hook prerouting priority dstnat;
    iifname "lan0" ip saddr 192.168.10.0/24 ip daddr != 192.168.10.20 tcp dport 80 dnat to 192.168.10.20:3129
  }
}
```

## 7. Problemes habituals

| Símptoma | Causa probable |
| --- | --- |
| `TCP_DENIED/403` al registre | Cap regla `http_access allow` coincideix (ordre, ACL de la xarxa) |
| El navegador demana credencials sense parar | Fitxer de contrasenyes, permisos o programa d'autenticació incorrectes |
| Connexió rebutjada al 3128 | Squid aturat o el tallafocs del servidor no permet el port |
| Funciona per HTTP i no per HTTPS | Falta `CONNECT` cap al 443 o s'ha posat transparent sense preparar l'HTTPS |
| Bucle en mode transparent | La redirecció també captura el trànsit del mateix Squid |

## 8. Monitoratge

- `access.log`: temps, client, resultat (`TCP_HIT`, `TCP_MISS`, `TCP_DENIED`), mida, URL i usuari.
- **SquidAnalyzer** o **Lightsquid**: informes web per usuari, lloc i dia.
- `squidclient mgr:info`: estadístiques de la memòria cau (percentatge d'encerts).

## 9. Proxy invers

El proxy invers rep les peticions d'internet i les passa al servidor intern. El client no veu mai el servidor real.

```nginx
# /etc/nginx/sites-available/web.empresa.lab (a proxy01, a la DMZ)
server {
    listen 443 ssl;
    server_name web.empresa.lab;
    ssl_certificate     /etc/ssl/certs/web.empresa.lab.crt;
    ssl_certificate_key /etc/ssl/private/web.empresa.lab.key;
    ssl_protocols TLSv1.2 TLSv1.3;

    location / {
        proxy_pass http://172.16.0.10:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto https;
    }
}
```

HAProxy fa el mateix i, a més, reparteix la càrrega entre diversos servidors: el veuràs a l'[A7](a7-alta-disponibilitat.md).

## 10. Comprovació

**Pt6:** `squid.conf` comentat; prova de memòria cau (`TCP_MISS` i després `TCP_HIT`); usuari autenticat i
usuari rebutjat; dominis bloquejats i horari; client configurat amb PAC; mode transparent amb la regla del
tallafocs; dos problemes provocats resolts; informe de SquidAnalyzer; proxy invers amb TLS que publica la web de
la DMZ, comprovat des de la WAN.

## Autoavaluació

??? question "Quina diferència hi ha entre un proxy directe i un d'invers?"
    El directe treballa per als usuaris interns que surten a internet; l'invers treballa per als servidors
    publicats i rep les peticions que arriben de fora.

??? question "Per què no es pot autenticar en mode transparent?"
    Perquè el client no sap que hi ha un proxy i no li envia les credencials.

??? question "Què indica TCP_HIT al registre de Squid?"
    Que la resposta s'ha servit des de la memòria cau, sense anar a internet.

??? question "Per què l'ordre de les línies http_access és important?"
    Perquè Squid aplica la primera que coincideix; un `allow` general per sobre anul·la els bloquejos de sota.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 5a Identifica els tipus de proxy, les seves característiques i funcions principals. | 1 |
| 5b Instal·la i configura un servidor proxy-cache. | 2, 3 |
| 5c Configura els mètodes d'autenticació en el proxy. | 5 |
| 5d Configura un proxy en mode transparent. | 6 |
| 5e Utilitza el servidor proxy per establir restriccions d'accés web. | 4 |
| 5f Soluciona problemes d'accés des dels clients cap al proxy. | 7 |
| 5g Realitza proves de funcionament del proxy, monitorant la seva activitat amb eines gràfiques. | 8 |
| 5h Configura un servidor proxy en mode invers. | 9 |
| 5i Elabora documentació relativa a la instal·lació, configuració i ús de servidors proxy. | 10 |

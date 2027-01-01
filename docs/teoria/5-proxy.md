# 5. Instal·lació i configuració de servidors *proxy*

!!! abstract "Resultat d'aprenentatge"
    **RA5.** Implanta servidors proxy, aplicant criteris de configuració que garanteixin el funcionament segur del servei.

    A la pràctica: [Guia del laboratori · A6](../a6-proxy.md).

## 5.1 Tipus de *proxy*. Característiques i funcions

Un **proxy** és un intermediari: rep la petició, la fa ell i torna la resposta. Hi ha **dues connexions**, no una.

```text
sense proxy:  client ◄───────────────────► servidor
amb proxy:    client ◄──► proxy ◄──► servidor
```

| | Proxy **directe** (*forward*) | Proxy **invers** (*reverse*) |
| --- | --- | --- |
| Treballa per a | Els **clients** | Els **servidors** |
| Qui el coneix | El client el té configurat | El client no sap que hi és |
| Amaga | Qui fa la petició | Quin servidor respon |
| Serveix per a | Controlar la navegació, memòria cau | Repartir càrrega, TLS, protegir aplicacions |
| Exemples | Squid | Nginx, HAProxy, Apache |

[![El proxy directe surt en nom de la gent de dins; l'invers rep en nom dels servidors](../assets/images/proxy-directe-invers.svg){ width="800" loading=lazy }](../assets/images/proxy-directe-invers.svg)

### Altres classificacions

| Tipus | Característica |
| --- | --- |
| **Proxy cau** (*cache*) | Desa còpies per no tornar-les a baixar |
| **Transparent** | Intercepta el trànsit sense configurar el client |
| **Anònim** | No envia l'adreça del client al servidor |
| **SOCKS** | Fa passar qualsevol protocol, sense entendre'l |

### Funcions

- **Control**: quines webs, qui i quan.
- **Registre** de la navegació.
- **Estalvi** d'ample de banda.
- **Seguretat**: filtratge de programari maliciós, un sol punt de sortida.
- **Autenticació** d'usuaris.

!!! warning "Registrar la navegació"
    El registre conté dades personals. Les persones n'han d'estar informades, i s'ha de conservar només el temps necessari.

## 5.2 Instal·lació de servidors *proxy*

### Decisions prèvies

| Pregunta | Afecta |
| --- | --- |
| Quants usuaris? | CPU i memòria |
| Amb memòria cau? | Disc |
| On el posem? | DMZ o xarxa de servidors |
| Què passa si cau? | Redundància |

### Passos

1. Instal·lar una versió amb suport des del repositori oficial.
2. Definir la **xarxa autoritzada** i denegar la resta.
3. Triar el port (3128 és el de Squid).
4. Comprovar la configuració abans d'aplicar-la.
5. Obrir el tallafoc només des de la xarxa interna.
6. **Bloquejar la navegació directa**: si no, qualsevol se salta el proxy.
7. Provar i revisar registres.

```text title="Squid: el mínim"
http_port 3128
acl interna src 192.168.10.0/24
http_access allow interna
http_access deny all
```

!!! danger "Proxy obert"
    Un proxy que accepta peticions de qualsevol es fa servir per atacar altres des de la teva adreça. L'última regla és sempre `deny all`.

## 5.3 Instal·lació i configuració de clients *proxy*

| Mètode | Com | Quan |
| --- | --- | --- |
| **Manual** | Al sistema o al navegador | Pocs equips |
| **Directiva** | GPO o gestió centralitzada | Domini |
| **Fitxer PAC** | Un guió decideix per a cada adreça | Regles segons la destinació |
| **WPAD** | El client busca el PAC tot sol | S'ha d'evitar: es pot suplantar |
| **Variables d'entorn** | `http_proxy`, `https_proxy`, `no_proxy` | Ordres de Linux |
| **Transparent** | Cap configuració | Convidats |

```javascript title="Fitxer PAC"
function FindProxyForURL(url, host) {
  if (dnsDomainIs(host, ".empresa.lab")) return "DIRECT";
  return "PROXY proxy.empresa.lab:3128";
}
```

Les adreces internes han d'anar en **excepcions**: no té sentit que passin pel proxy.

### HTTP i HTTPS

Amb HTTP, el proxy veu tota la petició. Amb HTTPS, el client demana un túnel amb el mètode **CONNECT**:

```text
CONNECT www.example.org:443
```

El proxy només veu **el nom del servidor**, no la pàgina ni el contingut. Per veure-ho hauria de desxifrar el trànsit amb una CA pròpia instal·lada als clients (**inspecció TLS**): és delicat legalment i tècnicament, i no s'ha d'aplicar a banca ni salut.

## 5.4 Configuració de l'emmagatzematge en memòria cau d'un *proxy*

| Situació | Nom |
| --- | --- |
| Ho té i encara és vàlid | **Encert** (*hit*) |
| No ho té: ho demana | **Error** (*miss*) |
| Ho té però ha de preguntar si ha canviat | **Revalidació** |

El servidor mana amb les capçaleres:

| Capçalera | Significat |
| --- | --- |
| `Cache-Control: max-age=3600` | Vàlid una hora |
| `Cache-Control: no-store` | No es pot desar |
| `Cache-Control: private` | Només el navegador, no el proxy |
| `ETag`, `Last-Modified` | Per preguntar si ha canviat |

### Paràmetres

| Paràmetre | Decisió |
| --- | --- |
| Memòria | Objectes petits i molt demanats |
| Disc | Mida total |
| Mida màxima d'objecte | Desar o no fitxers grans |
| **Substitució** | Què s'esborra en omplir-se: LRU treu el que fa més temps que no es fa servir |

Avui gairebé tot és HTTPS, i un proxy directe **no pot desar** el que no veu. La memòria cau continua sent molt útil en **proxy invers** i per a repositoris de programari.

## 5.5 Configuració de filtres

Un filtre combina **llistes** (qui, què, quan) i **regles** (permetre o denegar).

| Criteri | Exemple |
| --- | --- |
| Origen | Xarxa d'alumnat |
| Usuari o grup | Professorat |
| Domini | `.example.com` |
| Categoria | Joc, contingut adult |
| Horari | Dilluns a divendres, de 8 a 15 h |
| Port o mètode | Només 80 i 443 |
| Tipus o mida | Executables |

```text title="Squid"
acl alumnat  src 192.168.20.0/24
acl lectiu   time MTWHF 08:00-15:00
acl blocat   dstdomain "/etc/squid/blocats.txt"

http_access deny  alumnat blocat lectiu
http_access allow alumnat
http_access deny  all
```

En una mateixa línia, les condicions s'han de complir **totes**. Les línies s'avaluen en ordre, i s'aplica la **primera** que coincideix.

| | Llista de bloqueig | Llista de permesos |
| --- | --- | --- |
| Es permet | Tot menys la llista | Només la llista |
| Ús | Navegació general | Servidors, quioscos, exàmens |

Amb HTTPS es pot filtrar pel **nom del servidor**, però no per la pàgina concreta.

## 5.6 Mètodes d'autenticació en un *proxy*

Si cal saber **qui** navega, no n'hi ha prou amb l'adreça de l'equip.

| Mètode | Com | Seguretat |
| --- | --- | --- |
| **Basic** | Usuari i contrasenya a cada petició, codificats però **no xifrats** | Baixa, si la connexió amb el proxy no va per TLS |
| **Digest** | Repte i resposta | Mitjana, antic |
| **NTLM** | Windows integrat | Obsolet |
| **Negotiate** (Kerberos) | Tiquet del domini, sense demanar res | **Alta** |

Els usuaris poden venir d'un fitxer local, LDAP, RADIUS o el domini.

El servidor intermediari respon **407** quan cal autenticar-se (el **401** és del servidor web).

!!! note "Transparent i autenticat, no"
    Un proxy transparent no pot demanar autenticació: el navegador no sap que hi és i no enviaria les credencials.

## Complements

### Proxy transparent

El tallafoc **redirigeix** el trànsit web cap al proxy sense que el client ho sàpiga.

| A favor | En contra |
| --- | --- |
| No cal tocar els clients | Sense autenticació |
| Ningú se'l salta | HTTPS només es pot controlar pel nom |
| Útil per a convidats | Costa més de diagnosticar |

### Proxy invers

```text
              ┌──► web01
client ──► proxy invers
              └──► web02
```

| Funció | Avantatge |
| --- | --- |
| **Terminació TLS** | Els certificats, en un sol lloc |
| **Repartiment de càrrega** | Diversos servidors sembla que siguin un |
| **Memòria cau** | Menys feina per als servidors |
| **Protecció** | Els servidors no són visibles; s'hi pot posar un WAF |
| **Diversos llocs** | Una sola adreça pública per a moltes webs |

L'aplicació veu l'adreça del proxy, no la del client. Per això s'afegeix `X-Forwarded-For`, i l'aplicació **només** se l'ha de creure si ve del seu proxy.

### Resoldre problemes

| Símptoma | On mirar |
| --- | --- |
| No carrega res | Servei actiu? Port? Tallafoc? |
| Error **403** | Una regla ho denega |
| Error **407** | Falta autenticació |
| Error **502** o **504** | El proxy no arriba al servidor |
| Només fallen webs internes | Excepcions |
| Funciona, però sense registre | El client no passa pel proxy |

### Seguir l'activitat

El registre dona hora, client, resultat, mida, adreça i usuari. Eines com GoAccess o SARG el converteixen en gràfiques: volum, webs més visitades, encerts de la memòria cau i peticions denegades.

## Aprofundiment

### Un matí de Squid, línia per línia

Registre real d'un proxy de prova, amb les columnes principals:

```text
TCP_MISS/200      200412  GET http://web.example:8081/logo.bin   -      HIER_DIRECT
TCP_MEM_HIT/200   200421  GET http://web.example:8081/logo.bin   -      HIER_NONE
TCP_DENIED/403      3423  GET http://www.joc.example:8081/       -      HIER_NONE
TCP_DENIED/407      3503  GET http://intranet.example:8081/      -      HIER_NONE
TCP_MISS/200         252  GET http://intranet.example:8081/      berta  HIER_DIRECT
TCP_TUNNEL/200      1694  CONNECT segur.example:8443             -      HIER_DIRECT
TCP_DENIED/403      3399  CONNECT segur.example:22               -      HIER_NONE
```

| Línia | Què ha passat |
| --- | --- |
| 1 | No el tenia: l'ha demanat al servidor (`HIER_DIRECT`) |
| 2 | **Encert**: servit des de la memòria, sense tocar el servidor (`HIER_NONE`) |
| 3 | Domini de la llista de bloqueig |
| 4 | Cal identificar-se |
| 5 | La mateixa petició amb usuari: ara hi surt `berta` |
| 6 | HTTPS: només es veu **el nom i el port** |
| 7 | Algú vol fer servir el proxy com a túnel cap al port 22: denegat |

La petició de la línia 6 era `https://segur.example:8443/nomines?dni=123`. Al registre no hi ha ni `nomines` ni el DNI: és el que veu, i el que **no** veu, un proxy sense inspecció TLS.

### Les tres regles que mai han de faltar

```text
acl SSL_ports port 443
acl CONNECT method CONNECT

http_access deny CONNECT !SSL_ports      # 1. cap túnel cap a altres ports
http_access allow interna                # 2. només la meva xarxa
http_access deny all                     # 3. ningú més
```

Sense la primera, `CONNECT` permet travessar el proxy amb **qualsevol** protocol. És la causa de la línia 7.

### *Basic* no protegeix la contrasenya

En autenticar-se amb *Basic*, el navegador envia a cada petició:

```text
Proxy-Authorization: Basic YmVydGE6TGFiMjY=
$ echo YmVydGE6TGFiMjY= | base64 -d
berta:Lab26
```

Base64 és una **codificació**, no un xifratge: qualsevol ho desfà. Si es fa servir, la connexió entre client i proxy ha d'anar per TLS (`https_port`), i en un domini és millor Kerberos.

### La memòria cau, en números

Un laboratori de 30 equips baixa la mateixa actualització de 800 MB per una línia de 300 Mbit/s:

| | Baixat d'Internet | Temps mínim |
| --- | --- | --- |
| Sense cau | 24 GB | 24 000 × 8 / 300 = 640 s, gairebé **11 minuts** amb la línia plena |
| Amb cau | 0,8 GB | **21 segons** d'Internet; la resta, per la xarxa local |

Funciona si el contingut va per HTTP o si el proxy és el repositori (com `apt-cacher-ng`). Amb HTTPS corrent, cada equip se'l baixarà sencer. Cal comprovar la **mida màxima d'objecte**: a Squid, per defecte és petita (4 MB) i una actualització no s'hi desaria.

### La comprovació de salut que menteix

HAProxy amb dos servidors. `web02` té el port obert, però l'aplicació respon error 500. Només comprovant el **port**:

```text
web01  web02  web01  web02       ← la meitat dels usuaris va a un servidor espatllat
```

Demanant una pàgina i exigint un 200:

```text
option httpchk GET /salut
http-check expect status 200
```

```text
web01 UP    L7OK  200
web02 DOWN  L7STS 500
web01  web01  web01  web01       ← web02 ha quedat fora
```

La pàgina `/salut` ha de comprovar el que l'aplicació necessita de debò (base de dades, disc), però **de pressa**: s'executa cada segon o dos.

### Qui és el client?

Darrere d'un proxy invers, l'aplicació rep totes les connexions des del **proxy**. L'adreça real va a la capçalera `X-Forwarded-For`, i aquí hi ha un parany: el client també la pot escriure.

| El client envia | HAProxy hi afegeix | Què s'ha de llegir |
| --- | --- | --- |
| Res | `X-Forwarded-For: 203.0.113.5` | L'únic valor |
| `X-Forwarded-For: 10.0.0.1` (fals) | Una **segona** capçalera amb l'adreça real | **L'últim** valor, el que ha posat el nostre proxy |

Una aplicació que agafa el primer valor es pot enganyar per saltar-se un filtre per adreça o per amagar-se als registres. Dues mesures: que el proxy **esborri** la capçalera que arriba de fora, i que el servidor només accepti connexions **del proxy**.

### Inspecció TLS: sí o no?

| A favor | En contra |
| --- | --- |
| Es detecta programari maliciós dins d'HTTPS | El proxy veu contrasenyes i dades de salut |
| Es pot filtrar per pàgina | La seva CA pot signar **qualsevol** web: si la roben, desastre |
| | Trenca aplicacions que comproven el certificat |
| | Cal base legal, informar-ne i excepcions |

En un centre educatiu, el més proporcionat sol ser filtrar per **nom** (DNS i SNI) i no desxifrar.

## Exercicis resolts

??? example "1. Què fan aquestes regles?"
    ```text
    acl profes src 192.168.30.0/24
    acl video  dstdomain .video.example
    http_access allow profes
    http_access deny video
    http_access allow all
    ```

    El professorat pot anar a tot arreu, la resta a tot menys als vídeos. Però hi ha un error greu: `allow all` deixa el proxy **obert** a qualsevol que hi arribi. Ha de ser `allow alumnat` (o la xarxa interna) i acabar amb `deny all`.

??? example "2. Escriure un filtre"
    A l'aula d'exàmens (192.168.40.0/24) només s'ha de poder entrar a `moodle.example.com`, en qualsevol horari.

    ```text
    acl examens src 192.168.40.0/24
    acl permes  dstdomain moodle.example.com
    http_access allow examens permes
    http_access deny  examens
    ```

    Abans de les regles generals. I al tallafoc, bloquejar la sortida directa d'aquesta xarxa, incloent-hi el DNS cap a fora i UDP 443. Cal comprovar que Moodle no carregui res d'altres dominis: si ho fa, es veurà als `403` del registre.

??? example "3. Diagnosticar"
    Els usuaris naveguen, però la web interna `intranet.empresa.lab` dona 503 a través del proxy. Des del servidor proxy, `curl http://intranet.empresa.lab` tampoc funciona. On és el problema?

    Al **proxy**, que no hi arriba: DNS intern mal configurat en aquell servidor, o el tallafoc entre la DMZ i la xarxa interna. La millor solució no és obrir-lo: les adreces internes han d'anar en l'**excepció** del client i no passar pel proxy.

??? example "4. Dimensionar"
    200 usuaris, amb pics de 40 connectats alhora a 5 Mbit/s. El registre fa 150 bytes per petició i cada usuari en fa 6 000 al dia. Quina targeta de xarxa i quant disc per a 90 dies?

    Trànsit: 40 × 5 = 200 Mbit/s, que **entren i surten** pel proxy: 400 Mbit/s. N'hi ha prou amb 1 Gbit/s. Registre: 200 × 6 000 × 150 = 180 MB al dia; en 90 dies, **16,2 GB** (molt menys comprimit). I la pregunta prèvia: calen 90 dies? És un registre de navegació de persones: com menys, millor.

## Preguntes de repàs

??? question "Un centre vol controlar on navega l'alumnat. Proxy directe o invers?"
    Directe: treballa per als clients.

??? question "Tens tres webs i una sola adreça pública. Quin proxy ajuda?"
    L'invers: rep totes les peticions i les reparteix segons el nom.

??? question "Has instal·lat el proxy, però alguns se'l salten traient-lo del navegador. Què falta?"
    Bloquejar al tallafoc la sortida directa als ports 80 i 443.

??? question "Pots bloquejar una pàgina concreta d'un lloc HTTPS?"
    No sense desxifrar el trànsit. Només es veu el nom del servidor.

??? question "Per què un proxy transparent no pot autenticar?"
    Perquè el navegador no sap que hi ha un proxy i no li enviaria les credencials.

??? question "Què vol dir l'error 407?"
    Que el proxy demana autenticació.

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

```text
usuaris ──► proxy directe ──► Internet
Internet ──► proxy invers ──► servidors web
```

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

# 3. Implantació de tècniques d'accés remot. Seguretat perimètrica

!!! abstract "Resultat d'aprenentatge"
    **RA3.** Implanta tècniques segures d'accés remot a un sistema informàtic, interpretant i aplicant el pla de seguretat.

    A la pràctica: [Guia del laboratori · A4](../a4-perimetre-vpn.md).

## 3.1 Elements bàsics de la seguretat perimètrica

El **perímetre** és la frontera entre la xarxa que controlem i la que no.

| Element | Funció |
| --- | --- |
| **Encaminador de frontera** | Connecta amb el proveïdor; primer filtre |
| **Tallafoc** | Decideix què passa |
| **DMZ** | Zona per als serveis públics |
| **Proxy** | Fa d'intermediari entre usuaris i web |
| **Passarel·la VPN** | Deixa entrar els usuaris remots |
| **IDS / IPS** | Detecta o atura atacs |
| **Equip de salt** (*bastion host*) | Únic punt per administrar els servidors |

El perímetre ja no és una línia clara: hi ha teletreball, mòbils i núvol. Continua sent necessari, però **no és suficient**: també cal verificar cada accés, encara que vingui de dins.

## 3.2 Perímetre de xarxa. Zones desmilitaritzades

Una **DMZ** és una xarxa separada on es posen els servidors que han de ser accessibles des d'Internet. Si un cau, l'atacant **encara no és** a la xarxa interna.

| Origen → destinació | Es permet |
| --- | --- |
| Internet → DMZ | Només els ports publicats (443, 25) |
| Internet → interna | **Res** |
| DMZ → interna | Gairebé res: el mínim i justificat |
| Interna → DMZ | El necessari |
| Interna → Internet | Navegació, sovint pel proxy |

La regla que més s'oblida és **DMZ → interna**. Si el servidor web pot arribar a tot arreu, la DMZ no serveix.

### Zones de risc

| Zona | Confiança |
| --- | --- |
| Internet | Cap |
| Convidats | Molt baixa |
| DMZ | Baixa |
| Usuaris | Mitjana |
| Servidors | Alta |
| Gestió | Molt alta, i molt restringida |

## 3.3 Arquitectura feble de subxarxa protegida

Una sola màquina, el **tallafoc de tres potes**, separa les tres zones.

```text
              Internet
                 │
            ┌────┴────┐
            │ tallafoc│──── DMZ (web, correu)
            └────┬────┘
                 │
            xarxa interna
```

| A favor | En contra |
| --- | --- |
| Barata i fàcil de gestionar | **Un sol punt de fallada** |
| Suficient per a una empresa petita | Si es compromet el tallafoc, cau tot |

## 3.4 Arquitectura forta de subxarxa protegida

Dos tallafocs, amb la DMZ al mig.

```text
 Internet ──► tallafoc extern ──► DMZ ──► tallafoc intern ──► xarxa interna
```

| A favor | En contra |
| --- | --- |
| Cal superar **dos** equips per arribar a dins | Més cost i més feina |
| Si són de fabricants diferents, un mateix error no afecta tots dos | Dues configuracions per mantenir coherents |

| | Feble | Forta |
| --- | --- | --- |
| Tallafocs | 1 | 2 |
| Barreres fins a la interna | 1 | 2 |
| On | Pime | Dades sensibles, organitzacions grans |

## 3.5 Xarxes privades virtuals. VPN

Una **VPN** crea un **túnel** xifrat sobre Internet. Dona:

- **Confidencialitat**: qui escolta només veu dades xifrades.
- **Integritat**: es detecta qualsevol canvi.
- **Autenticació** dels dos extrems.

| Tipus | Uneix | Exemple |
| --- | --- | --- |
| **Accés remot** | Una persona amb la xarxa | Teletreball |
| **Entre seus** (*site-to-site*) | Dues xarxes | Oficina i magatzem |

### Encapsulament

El paquet original va **dins** d'un altre. Per fora només es veuen les adreces dels dos extrems del túnel:

```text
[ IP pública │ capçalera VPN │ xifrat( IP interna │ dades ) ]
```

Una VPN **no** fa segur l'equip de l'usuari. Si és infectat, el túnel l'entra directament a la xarxa.

## 3.6 Beneficis i inconvenients envers a les línies dedicades

Una **línia dedicada** és una connexió física o contractada només per a l'empresa.

| | VPN per Internet | Línia dedicada |
| --- | --- | --- |
| Cost | Baix | Alt, i puja amb la distància |
| Posada en marxa | Hores | Setmanes |
| Ample de banda | El de l'accés a Internet | **Garantit** |
| Latència | Variable | Estable |
| Flexibilitat | Alta: des de qualsevol lloc | Punts fixos |
| Xifratge | Inclòs | **No necessàriament**: privada no vol dir xifrada |
| Acord de nivell de servei | Limitat | Sí |

Moltes empreses combinen totes dues coses: línia principal i VPN de reserva, o **SD-WAN**, que tria el camí segons l'aplicació.

## 3.7 Tècniques de xifratge. Clau pública i clau privada

| | Simètric | Asimètric |
| --- | --- | --- |
| Claus | Una, compartida | Parell: pública i privada |
| Velocitat | Alta | Baixa |
| Problema | Com es comparteix la clau? | És lent |
| Ús a la VPN | Xifrar el trànsit | Autenticar i acordar la clau |

### Com s'acorda una clau en una xarxa insegura

L'intercanvi **Diffie-Hellman** permet que dos extrems obtinguin el **mateix secret** sense enviar-lo mai. Per si sol no diu amb qui parles: cal autenticar-ho amb certificats o claus conegudes.

Si les claus són temporals, hi ha **secret cap endavant**: robar la clau d'un servidor no permet desxifrar converses antigues.

### 3.7.1 VPN a nivell de xarxa. SSL, IPSec

| | **IPsec** | **SSL/TLS** (OpenVPN i altres) | **WireGuard** |
| --- | --- | --- | --- |
| Nivell | Xarxa | Transport | Xarxa, sobre UDP |
| Ports | UDP 500 i 4500, ESP | Configurable; sovint 443 o 1194 | UDP, configurable (51820) |
| Configuració | Complexa | Mitjana | Senzilla |
| Ideal per a | Unir seus de fabricants diferents | Xarxes amb molts filtres | Accés remot ràpid |

El currículum diu SSL; avui és **TLS**: les versions de SSL estan prohibides per insegures.

**IPsec** té dues fases: primer els extrems s'autentiquen i creen un canal segur (**IKE**), i després negocien com es protegeixen les dades (**ESP**).

### 3.7.2 VPN a nivell d'aplicació. SSH

**SSH** xifra una sessió d'administració i també pot portar altres connexions a dins:

| Túnel | Què fa |
| --- | --- |
| **Local** (`-L`) | Un port del meu equip arriba a un servei remot |
| **Remot** (`-R`) | Un port del servidor arriba a un servei meu |
| **Dinàmic** (`-D`) | Fa de proxy SOCKS |

```bash title="Accedir a una web interna a través de l'equip de salt"
ssh -L 8443:intranet:443 usuari@salt.example.com
```

Serveix per a **una aplicació**, no per a tota la xarxa. És pràctic per administrar; per a molts usuaris, una VPN.

SSH segur: **claus** en lloc de contrasenyes, sense accés directe de `root`, i només des d'on cal.

## 3.8 Servei d'accés remot

Un **servidor d'accés remot** és la passarel·la que rep els usuaris de fora, comprova qui són i els deixa arribar a allò que els toca.

### 3.8.1 Protocols d'autenticació

| Protocol | Com funciona | Es recomana? |
| --- | --- | --- |
| **PAP** | Envia la contrasenya en clar | No, tret que vagi dins d'un túnel TLS |
| **CHAP** | Repte i resposta: la contrasenya no viatja | Antic |
| **MS-CHAPv2** | Versió de Microsoft | Només dins d'un túnel TLS |
| **EAP** | Marc que admet molts mètodes | Sí |
| **EAP-TLS** | Certificats als dos extrems | Sí, el més segur |

### 3.8.2 Configuració de paràmetres d'accés

| Paràmetre | Decisió |
| --- | --- |
| Qui | Grup d'usuaris autoritzats, no tothom |
| Com | Contrasenya **i** segon factor, o certificat |
| Quan | Horari, si té sentit |
| D'on | Països o adreces, si és possible |
| **On** arriba | Només els recursos necessaris |
| Adreces | Rang propi per als clients VPN |
| DNS | El de la xarxa interna |
| Sessió | Caducitat i desconnexió per inactivitat |
| Registre | Qui, quan, des d'on i quant de temps |

**Túnel complet**: tot el trànsit passa per l'empresa. **Túnel dividit**: només el de l'empresa. El primer controla més; el segon carrega menys la línia.

### 3.8.3 Servidors d'autenticació

Si cada equip tingués els seus usuaris, donar de baixa una persona obligaria a repassar-los tots. Un servidor central ho resol.

| | **RADIUS** | **TACACS+** | **LDAP / Active Directory** |
| --- | --- | --- | --- |
| Ús típic | VPN, Wi-Fi, 802.1X | Administrar equips de xarxa | Directori d'usuaris |
| Transport | UDP 1812 i 1813 | TCP 49 | TCP 389, 636 amb TLS |
| Xifra | Només la contrasenya | Tot el contingut | Tot, amb TLS |

Fan tres funcions, l'**AAA**:

1. **Autenticació**: qui ets?
2. **Autorització**: què pots fer?
3. **Registre** (*accounting*): què has fet?

```text
usuari ──► passarel·la VPN ──RADIUS──► servidor ──LDAP──► directori
```

La passarel·la **no decideix**: pregunta. RADIUS protegeix poc els missatges, i per això va per una xarxa de gestió o dins de TLS (RadSec).

## Complements

### Protocols segurs i el seu ús

| Insegur | Segur | Port |
| --- | --- | --- |
| Telnet | SSH | 22 |
| FTP | SFTP | 22 |
| HTTP | HTTPS | 443 |
| LDAP | LDAPS | 636 |
| SMTP d'enviament sense xifrar | SMTP amb TLS | 465 o 587 |
| IMAP | IMAPS | 993 |
| Escriptori remot obert a Internet | El mateix, **dins d'una VPN** | — |

### El pla de seguretat

Un **pla de seguretat** diu què es protegeix, de què, amb quines mesures, qui n'és responsable i com es comprova. La configuració de la passarel·la ha de ser la **traducció** del pla: si una regla no hi surt, sobra la regla o falta al pla.

## Aprofundiment

### Què veu qui escolta

El mateix accés, amb tres protocols:

| | Telnet | SSH | VPN i després SSH |
| --- | --- | --- | --- |
| Adreces | Client i servidor | Client i servidor | Només els extrems del túnel |
| Servei que es fa servir | Sí | Sí, pel port | **No** |
| Usuari i contrasenya | **Sí** | No | No |
| Ordres i respostes | **Sí** | No | No |
| Volum i horari | Sí | Sí | Sí |

El xifratge amaga el **contingut**, no que hi ha comunicació. Fins i tot amb VPN es pot saber que algú treballa a les tres de la matinada.

### L'intercanvi de claus, amb números petits

La Berta i en Pau es posen d'acord en veu alta en dos nombres: *p* = 23 i *g* = 5.

| | Berta | Pau |
| --- | --- | --- |
| Secret, no el diu mai | *a* = 6 | *b* = 15 |
| Calcula i envia | 5⁶ mod 23 = **8** | 5¹⁵ mod 23 = **19** |
| Amb el que rep | 19⁶ mod 23 = **2** | 8¹⁵ mod 23 = **2** |

Tots dos obtenen **2** sense haver-lo enviat. Qui escolta coneix 23, 5, 8 i 19, i hauria de descobrir el 6 o el 15. Amb números petits és fàcil; amb els reals, de centenars de xifres, inviable.

El punt feble: si algú es posa **al mig**, pot fer un intercanvi amb cada un. Per això cal autenticar, amb un certificat o una clau coneguda. És el que comprova SSH quan avisa que l'empremta del servidor ha canviat.

### RADIUS per dins

Un servidor FreeRADIUS i una petició de prova (sortides reals):

```text
$ radtest berta Lab26 127.0.0.1 0 testing123
Received Access-Accept
    Tunnel-Type = VLAN
    Tunnel-Medium-Type = IEEE-802
    Tunnel-Private-Group-Id = "20"

$ radtest berta dolenta 127.0.0.1 0 testing123
Received Access-Reject
```

La resposta no diu només **sí o no**: també diu **a quina VLAN** ha d'anar la Berta. Això és l'**autorització**. I el que viatja per la xarxa:

```text
…  6265 7274 61 …        b e r t a      ← l'usuari, en clar
…  c292 90e7 85f1 0b2f … ← la contrasenya, amagada amb el secret compartit
```

RADIUS clàssic només amaga la contrasenya, i amb un mètode antic (MD5). Tres conseqüències:

- El secret compartit ha de ser **llarg i aleatori**, i diferent per a cada equip. `testing123` és el valor d'exemple: deixar-lo és un error habitual.
- El trànsit va per la xarxa de gestió, dins d'una VPN o amb **RadSec** (TLS).
- El servidor ha d'exigir l'atribut `Message-Authenticator`, que evita respostes falsificades (*BlastRADIUS*, 2024).

### Els tres túnels de SSH, amb un cas cadascun

| Cas | Ordre | Què obres |
| --- | --- | --- |
| Veure la web del SAI, que només és a la xarxa de gestió | `ssh -L 8443:10.0.99.20:443 salt` | `https://localhost:8443` al teu equip |
| Ensenyar a un company una web que tens al portàtil | `ssh -R 9000:localhost:3000 servidor` | El port 9000 del servidor |
| Navegar des de la xarxa de l'escola | `ssh -D 1080 salt` | Un proxy SOCKS al teu equip |

A `-L 8443:10.0.99.20:443`, l'adreça del mig la resol **el servidor**, no tu: per això hi pots arribar.

!!! warning "Un túnel també és una porta"
    `-R` pot publicar un servei intern sense que el tallafoc ho vegi. A l'empresa es desactiva allà on no cal (`AllowTcpForwarding no`) i fer-ne servir un sense permís pot incomplir la política de seguretat.

### Triar una solució d'accés remot

| Necessitat | Solució | Per què |
| --- | --- | --- |
| 40 persones amb portàtil de l'empresa | VPN amb certificat i MFA | Equip conegut i persona comprovada |
| Unir l'oficina i el magatzem | IPsec entre seus | Sempre activa, sense que ningú faci res |
| Un proveïdor arregla una aplicació | Accés web publicat o equip de salt, amb caducitat | No cal donar-li **tota la xarxa** |
| Persones amb ordinador propi | Escriptori virtual o portal web | Les dades no surten de l'empresa |
| Un tècnic, de tant en tant | SSH per l'equip de salt | Registre i mínim accés |

La VPN clàssica dona accés **a una xarxa**; les solucions de confiança zero, **a una aplicació**. La segona limita molt més el dany si roben el compte.

### Del pla a la configuració

| Frase del pla | Traducció |
| --- | --- |
| «El personal extern només accedeix a l'ERP» | Grup `vpn-externs`; regla cap a 10.10.10.40:443 i res més |
| «Cap accés amb un sol factor» | MFA obligatori al servidor RADIUS |
| «Els accessos es conserven un any» | Registre centralitzat amb retenció de 365 dies |
| «En plegar, l'accés es retira el mateix dia» | La VPN consulta el directori; no hi ha usuaris locals |

La darrera fila és la prova del cotó: **es dona de baixa un compte de prova i s'intenta entrar**.

## Exercicis resolts

??? example "1. Situar els servidors"
    Una empresa té web públic, base de dades del web, correu, servidor de fitxers i controlador de domini. On va cada un?

    **DMZ**: el web i la passarel·la de correu. **Xarxa de servidors**: base de dades, fitxers, controlador i bústies. La web necessita la base: s'obre **només** de la web a la base i al seu port. Posar la base a la DMZ «perquè és del web» és un error: les dades són el que es vol protegir.

??? example "2. Feble o forta?"
    Una gestoria de 9 persones i un hospital demanen el disseny del perímetre. Què proposes?

    Gestoria: arquitectura **feble**, un tallafoc de tres potes amb suport i còpia de la configuració. Un segon equip costaria més de mantenir que el que aporta. Hospital: arquitectura **forta**, amb dos tallafocs de fabricants diferents, cada nivell duplicat, i segmentació interna per a l'equipament mèdic.

??? example "3. La VPN connecta però no veig res"
    L'usuari rep l'adreça 10.99.0.12, fa ping a la passarel·la del túnel i no arriba al servidor 10.10.10.20. Quines tres causes proves primer?

    1. El tallafoc no permet el pas de la xarxa VPN a la de servidors. 2. El servidor (o el seu encaminador) **no sap tornar** a 10.99.0.0/24. 3. La xarxa de casa de l'usuari fa servir **les mateixes adreces** que l'empresa. La tercera és la més difícil de veure: per això una empresa no hauria de fer servir 192.168.1.0/24.

??? example "4. Calcular el cost"
    Línia dedicada: 650 €/mes. VPN: dues fibres de 60 €/mes i 1 200 € d'equips. A quants mesos surt a compte la VPN?

    Diferència mensual: 650 − 120 = 530 €. 1 200 / 530 = 2,3: al **tercer mes**. Però si una hora aturats costa 2 000 €, dues caigudes sense compensació a l'any canvien la decisió. L'opció intermèdia: fibra i una segona línia d'un altre operador.

## Preguntes de repàs

??? question "Per què el servidor web públic no ha de ser a la xarxa interna?"
    Perquè si el comprometen, l'atacant ja seria a dins. A la DMZ encara ha de superar una altra barrera.

??? question "Quina és la diferència principal entre l'arquitectura feble i la forta?"
    La feble té un sol tallafoc per a tot; la forta en té dos, amb la DMZ al mig.

??? question "Una línia dedicada és confidencial?"
    És privada, però no necessàriament xifrada: l'operador podria veure'n el trànsit. Si cal, s'hi posa xifratge a sobre.

??? question "Per què una VPN fa servir xifratge asimètric i simètric?"
    L'asimètric serveix per autenticar i acordar una clau; el simètric, molt més ràpid, xifra les dades.

??? question "Un empleat es connecta per VPN amb el portàtil infectat. El protegeix el túnel?"
    No. El túnel protegeix el trajecte, però porta la infecció fins a la xarxa interna.

??? question "Què guanya l'empresa amb un servidor RADIUS?"
    Un sol lloc per donar d'alta, de baixa i registrar els accessos de la VPN, la Wi-Fi i la xarxa.

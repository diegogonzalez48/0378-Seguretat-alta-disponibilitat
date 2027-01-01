# 6. Implantació de solucions d'alta disponibilitat

!!! abstract "Resultat d'aprenentatge"
    **RA6.** Implanta solucions d'alta disponibilitat emprant tècniques de virtualització i configurant els entorns de prova.

    A la pràctica: [Guia del laboratori · A7](../a7-alta-disponibilitat.md).

## 6.1 Definició i objectius

L'**alta disponibilitat** (HA) és la capacitat d'un sistema de continuar donant servei encara que falli algun component. L'objectiu no és que res no falli, sinó que **no es noti**.

### Mesurar-la

```text
disponibilitat = temps en servei / temps total
```

| Disponibilitat | Aturada màxima a l'any |
| --- | --- |
| 99 % | 3,65 dies |
| 99,9 % | 8,8 hores |
| 99,99 % | 53 minuts |
| 99,999 % | 5,3 minuts |

| Sigla | Què mesura |
| --- | --- |
| **MTBF** | Temps mitjà entre fallades |
| **MTTR** | Temps mitjà de reparació |
| **RTO** | Temps màxim acceptable per recuperar el servei |
| **RPO** | Dades que es poden perdre, en temps |

La disponibilitat millora fent que falli menys (més MTBF) o, sovint més barat, **reparant més de pressa** (menys MTTR).

### En sèrie i en paral·lel

[![Dos servidors del 99 % donen 98,01 % en sèrie i 99,99 % en paral·lel](../assets/images/serie-paral-lel.svg){ width="800" loading=lazy }](../assets/images/serie-paral-lel.svg)

- **En sèrie** (tots calen): es multipliquen. Dos components del 99 % donen 98,01 %.
- **En paral·lel** (n'hi ha prou amb un): dos del 99 % donen 99,99 %, si les fallades són independents.

Un **punt únic de fallada** (SPOF) és un component que, si cau, ho atura tot. Dissenyar HA és buscar-los i eliminar-los: disc, font, commutador, línia, servidor, sala… i la persona que és l'única que sap com funciona.

### Quan val la pena

| Pregunta | |
| --- | --- |
| Quant costa una hora aturats? | Si és menys que la solució, potser no cal |
| Quins serveis són crítics? | No tots |
| Fora d'horari també? | Canvia molt el cost |

## 6.2 Anàlisi de configuracions d'alta disponibilitat

### 6.2.1 Funcionament ininterromput

| Component | Redundància |
| --- | --- |
| Corrent | Dues fonts, dues línies, SAI, grup electrogen |
| Discos | RAID amb recanvi |
| Xarxa | Dues targetes agregades (LACP), dos commutadors |
| Passarel·la | Dos encaminadors amb VRRP |
| Internet | Dos proveïdors |
| Servidor | Clúster |
| Edifici | Segon centre |

Els components de **connexió en calent** (*hot swap*) es canvien sense apagar.

### 6.2.2 Integritat de dades i recuperació de servei

De res no serveix recuperar el servei amb dades dolentes.

#### Nivells de RAID

| Nivell | Discos mínims | Capacitat útil | Suporta |
| --- | --- | --- | --- |
| **0** | 2 | Tota | **Cap** fallada |
| **1** | 2 | La meitat | 1 disc |
| **5** | 3 | n − 1 | 1 disc |
| **6** | 4 | n − 2 | 2 discos |
| **10** | 4 | La meitat | 1 per parella |

Mentre es reconstrueix un RAID 5 amb discos grans, una segona fallada ho perd tot. Per això amb discos grans es prefereix el 6 o el 10.

!!! warning "RAID, rèplica i instantània no són còpies"
    Protegeixen d'una avaria, però un esborrat o un xifratge es **replica a l'instant**. Continua fent falta la còpia 3-2-1.

#### Replicació

| | Síncrona | Asíncrona |
| --- | --- | --- |
| Confirma | Quan és als dos llocs | Quan és al primer |
| Pèrdua possible | Cap | Els últims segons o minuts |
| Distància | Curta | Llarga |
| Rendiment | Més lent | Millor |

### 6.2.3 Servidors redundants

| Model | Com treballa | Commutació |
| --- | --- | --- |
| **Reserva freda** | Apagat; s'engega si cal | Hores |
| **Reserva tèbia** | Engegat, amb dades recents | Minuts |
| **Reserva calenta** | A punt i sincronitzat | Segons |
| **Actiu-passiu** | Un treballa, l'altre espera | Segons |
| **Actiu-actiu** | Treballen tots | Gairebé no es nota |

En **actiu-actiu**, si cau un node, els altres han de poder amb **tota** la càrrega. Dos servidors al 80 % no són redundants.

#### Adreça virtual

Els clients fan servir una **IP virtual**. El protocol **VRRP** decideix qui la té: si el principal deixa d'enviar anuncis, el secundari se la queda.

```text
        192.168.10.100  (virtual)
          │
   ┌──────┴──────┐
 lb01 (principal)  lb02 (reserva)
```

### 6.2.4 Sistemes de clúster

Un **clúster** és un grup de màquines que treballen com una de sola.

| Tipus | Objectiu |
| --- | --- |
| **Alta disponibilitat** | Que el servei continuï |
| **Repartiment de càrrega** | Atendre més peticions |
| **Alt rendiment** (HPC) | Calcular més de pressa |

#### Quòrum i cervell dividit

Si dos nodes deixen de veure's però tots dos funcionen, cada un pot creure que l'altre ha mort i **tots dos** escriure les mateixes dades. És el **cervell dividit** (*split-brain*).

- **Quòrum**: només continua el grup amb **majoria** de vots. Per això es fan servir **tres** nodes, o dos i un testimoni.
- **Aïllament** (*fencing*): s'apaga o es desconnecta el node dubtós abans d'aixecar els seus serveis.

| Nodes | Majoria | Poden fallar |
| --- | --- | --- |
| 2 | 2 | 0 |
| 3 | 2 | 1 |
| 4 | 3 | 1 |
| 5 | 3 | 2 |

Quatre nodes no toleren més fallades que tres.

### 6.2.5 Balanceig de càrrega

Un **balancejador** reparteix les peticions entre servidors i deixa d'enviar-ne als que no responen.

| Algorisme | Reparteix |
| --- | --- |
| **Rotació** (*round robin*) | Per torns |
| **Ponderat** | Més als més potents |
| **Menys connexions** | Al menys ocupat |
| **Per origen** | El mateix client, sempre al mateix servidor |

| Nivell | Decideix amb |
| --- | --- |
| **4** | IP i port; ràpid |
| **7** | Adreça web, galetes; més flexible |

- **Comprovació de salut**: ha de provar el servei de debò, no només que el port és obert.
- **Persistència de sessió**: si la sessió es desa al servidor, el client ha de tornar al mateix. És millor desar-la en un lloc comú.
- El balancejador també pot ser un SPOF: se'n posen **dos**.

## 6.3 Instal·lació i configuració de solucions d'alta disponibilitat

1. **Analitzar**: serveis crítics, RTO i RPO, SPOF.
2. **Dissenyar** la redundància a cada capa.
3. Preparar nodes **iguals**: versions, hora i noms.
4. Xarxa pròpia per al clúster, millor redundant.
5. Emmagatzematge compartit o replicat.
6. Configurar quòrum i aïllament.
7. Definir els recursos i on s'han d'executar.
8. **Provar les fallades**: treure un cable, apagar un node, aturar el servei.
9. Mesurar el temps de commutació i comparar-lo amb l'RTO.
10. Documentar i repetir la prova periòdicament.

| Capa | Programari habitual |
| --- | --- |
| IP virtual | keepalived |
| Balanceig | HAProxy, Nginx |
| Clúster de serveis | Pacemaker i Corosync |
| Bases de dades | Rèplica de PostgreSQL, Galera |
| Emmagatzematge | Ceph, DRBD, ZFS amb rèplica |
| Virtualització | Proxmox VE, VMware, Hyper-V |

**Tornar al node original** (*failback*) convé fer-ho a mà: si és automàtic i el node falla a estones, el servei va i ve.

## 6.4 Virtualització de sistemes

La **virtualització** executa diversos sistemes en un sol equip físic. L'**hipervisor** reparteix els recursos.

| | Tipus 1 | Tipus 2 |
| --- | --- | --- |
| S'executa sobre | El maquinari | Un sistema operatiu |
| Rendiment | Alt | Menor |
| Ús | Servidors | Proves i aula |
| Exemples | Proxmox VE (KVM), ESXi, Hyper-V | VirtualBox |

### Màquina virtual i contenidor

| | Màquina virtual | Contenidor |
| --- | --- | --- |
| Inclou | Sistema complet amb nucli | L'aplicació i les seves dependències |
| Nucli | Propi | **Compartit** amb l'amfitrió |
| Arrencada | Desenes de segons | Segons o menys |
| Aïllament | Fort | Menor |

## 6.5 Possibilitats de la virtualització de sistemes

| Possibilitat | Avantatge |
| --- | --- |
| **Consolidar** | Menys equips, consum i espai |
| **Aïllar** | Un servei per màquina |
| **Clonar i fer plantilles** | Desplegar en minuts |
| **Instantànies** | Tornar enrere després d'un canvi |
| **Migrar en calent** | Moure una màquina engegada a un altre node |
| **Independència del maquinari** | Restaurar en un altre servidor |

Els riscos: si cau l'amfitrió, **cauen totes** les màquines; és fàcil crear-ne massa i oblidar-les; i l'hipervisor és un objectiu molt valuós, que s'administra des d'una xarxa separada.

## 6.6 Eines per a la virtualització

| Eina | Tipus | Llicència |
| --- | --- | --- |
| **Proxmox VE** | 1, amb KVM i contenidors LXC | Lliure, suport de pagament |
| **VMware ESXi** | 1 | Comercial |
| **Microsoft Hyper-V** | 1 | Amb Windows |
| **XCP-ng** | 1 (Xen) | Lliure |
| **VirtualBox** | 2 | Base lliure |
| **Docker, Podman** | Contenidors | Lliures |
| **Kubernetes** | Orquestració de contenidors | Lliure |

Criteris per triar: suport, cost de llicències, migració en calent, còpies integrades, comunitat i coneixements de l'equip.

## 6.7 Configuració i ús de màquines virtuals

| Recurs | Consell |
| --- | --- |
| **CPU** | Es pot assignar més del que hi ha, amb moderació |
| **Memòria** | Evitar sobreassignar-la en producció |
| **Disc** | Controladors VirtIO; discos fins (*thin*) amb vigilància de l'espai real |
| **Xarxa** | Pont, NAT, interna o només amfitrió |

| Mode de xarxa | La màquina veu |
| --- | --- |
| **Pont** | La xarxa física, com un equip més |
| **NAT** | Internet a través de l'amfitrió |
| **Interna** | Només altres màquines de la mateixa xarxa |
| **Només amfitrió** | L'amfitrió i les altres màquines |

Bones pràctiques: instal·lar les eines de convidat, noms clars, plantilles sense claus repetides i instantànies **curtes**: si s'acumulen, ocupen espai i perden rendiment.

## 6.8 Alta disponibilitat i virtualització

En un clúster d'hipervisors, si cau un node, les seves màquines **s'engeguen soles** en un altre.

| | Migració en calent | HA |
| --- | --- | --- |
| Quan | Manteniment **previst** | Fallada **inesperada** |
| Aturada | Cap o gairebé cap | El temps de detectar i arrencar |
| La màquina | No es reinicia | **Es reinicia** |

Condicions:

- Mínim **tres** nodes, o dos i un testimoni.
- Disc accessible des de tots (compartit) o replicat.
- Recursos lliures perquè els altres assumeixin la càrrega: regla **N+1**.
- Regles perquè dos servidors redundants **no estiguin al mateix node** (antiafinitat).

L'HA de l'hipervisor no detecta que una aplicació s'ha penjat dins d'una màquina que funciona. Per a això cal redundància **al servei**.

## 6.9 Simulació de serveis mitjançant virtualització

La virtualització permet reproduir en un sol equip una infraestructura sencera i **trencar-la sense por**.

| Prova | Què s'observa |
| --- | --- |
| Apagar un node | Temps fins que respon l'altre |
| Desconnectar la xarxa del clúster | Quòrum i aïllament |
| Omplir el disc | Alertes |
| Treure un disc del RAID | Degradació i reconstrucció |
| Moltes peticions alhora | Repartiment i límits |

```bash title="Mesurar el tall durant una commutació"
while true; do
  date +%T; curl -s -o /dev/null -m 1 -w '%{http_code}\n' http://192.168.10.100/
  sleep 1
done
```

L'entorn de prova ha de ser **semblant** al real i **separat**: ni les mateixes adreces ni dades reals.

## Complements

### Créixer

| | Escalar verticalment | Escalar horitzontalment |
| --- | --- | --- |
| Com | Un servidor més gran | Més servidors |
| Límit | El maquinari | El disseny de l'aplicació |
| Disponibilitat | Continua sent un SPOF | Millora |

Per a una demanda que creix, cal **mesurar** l'evolució, preveure quan s'esgotarà cada recurs i decidir abans: ampliar, repartir o passar una part al núvol.

### Documentar una solució

Esquema amb els SPOF eliminats i els que queden, RTO i RPO, comportament previst davant de cada fallada, resultat de l'última prova i procediment manual per si l'automàtic no funciona.

## Aprofundiment

### Una commutació cronometrada

Dos servidors amb **keepalived** i l'adreça virtual `192.168.77.100`. Un client demana la pàgina deu cops per segon mentre es desconnecta el principal (resultat real):

```text
27 respostes   lb01
 9 intents     --          ← sense servei
54 respostes   lb02
```

El tall va durar uns **3,7 segons**. No és casualitat; VRRP té una fórmula:

> espera = 3 × interval + (256 − prioritat) / 256
> Amb un anunci cada segon i prioritat 60: 3 × 1 + 196 / 256 = **3,77 s**

Es pot reduir l'interval, però amb una xarxa carregada es perdrien anuncis i hi hauria commutacions sense motiu. Un botó de recàrrega ja cobreix 4 segons; per a una trucada de veu, són molts.

El que **no** es veu en aquesta prova: les sessions obertes. Si la cistella de la compra es desava a la memòria de `lb01`, s'ha perdut.

### Per què funciona RAID 5

La paritat és un **XOR** (O exclusiu) dels altres blocs:

```text
disc 1:   N  O  M  I  N  E  S  ␣
disc 2:   F  A  C  T  U  R  E  S
paritat:  08 0e 0e 1d 1b 17 16 73
```

S'espatlla el disc 2. Disc 1 XOR paritat = `FACTURES`. Es recupera **sense haver-ne cap còpia**. I si se n'espatllen dos, no hi ha prou informació.

La reconstrucció llegeix **sencers** tots els altres discos. Amb quatre discos de 16 TB a 200 MB/s:

| | |
| --- | --- |
| Temps mínim | 16 TB / 200 MB/s = **22 hores**, i més si el servidor treballa |
| Dades que cal llegir sense cap error | 48 TB |
| Probabilitat teòrica de trobar un error de lectura (1 cada 10¹⁵ bits) | Un **32 %** |

La xifra és pessimista, perquè els discos reals solen anar millor que l'especificació, però explica per què amb discos grans es tria RAID 6 o 10. Un sistema com ZFS, a més, només reconstrueix el que hi ha ocupat i detecta dades corruptes amb resums.

### Calcular la disponibilitat d'un servei

Un web depèn, **en sèrie**, de tres elements:

| Element | Disponibilitat |
| --- | --- |
| Servidor | 99,9 % |
| Línia d'Internet | 99,5 % |
| Corrent | 99,95 % |
| **Conjunt** | 0,999 × 0,995 × 0,9995 = **99,35 %** → 57 hores l'any |

El conjunt és **pitjor que el pitjor** dels elements. On s'inverteix? Doblant la línia (dos operadors, 99,9975 %):

> 0,999 × 0,999975 × 0,9995 = **99,85 %** → 13 hores l'any

Doblar el servidor hauria millorat molt menys. Primer es calcula, i després es compra.

I una altra via: amb un MTBF de 2 000 hores, passar l'MTTR de 4 hores a 1 puja del 99,80 % al 99,95 %. Un **recanvi al calaix** i un procediment escrit són alta disponibilitat barata.

### Dimensionar un clúster amb N+1

Tres nodes amb 128 GB de memòria cadascun, dels quals 8 són per a l'hipervisor:

- Memòria total per a màquines: 3 × 120 = 360 GB.
- **Utilitzable amb N+1**: 2 × 120 = **240 GB**. La resta s'ha de deixar lliure.
- Si es fan servir 300 GB, el clúster funciona… fins al dia que cau un node i **no hi caben**.

Cal vigilar-ho: les màquines noves es van menjant la reserva a poc a poc, i ningú ho nota fins que fa falta.

### Rèplica, instantània i còpia, davant de quatre desastres

| Desastre | RAID | Rèplica | Instantània | Còpia fora |
| --- | :-: | :-: | :-: | :-: |
| S'espatlla un disc | ✔ | ✔ | — | ✔, lenta |
| Algú esborra una carpeta | — | — | ✔ | ✔ |
| *Ransomware* amb permisos d'administrador | — | — | Pot esborrar-les | ✔ si és immutable |
| Incendi | — | ✔ si és a un altre lloc | — | ✔ |

Cap columna ho té tot. L'**RTO** baix el dona la redundància; protegir-se dels errors i dels atacs, la còpia.

### Provar-ho com cal

| Prova | Què es mesura | Error que descobreix |
| --- | --- | --- |
| Treure el cable del principal | Segons de tall | Interval massa llarg |
| Matar només el servei, no la màquina | Si commuta | VRRP no mira el servei: cal `track_script` |
| Tallar la xarxa **entre** nodes | Si hi ha dos principals | Falta de quòrum |
| Apagar de cop el node amb més càrrega | Si la resta ho aguanta | Falta de reserva |
| Tornar a engegar el primer | Si hi ha un segon tall | *Failback* automàtic |
| Restaurar una còpia en un altre lloc | Hores reals | RTO fals |

La segona fila és clàssica: keepalived veu que la màquina és viva, però Nginx està aturat i ningú rep la web.

## Exercicis resolts

??? example "1. Trobar els SPOF"
    Dos servidors web, un balancejador, una base de dades, dos commutadors i una línia. Quins són els punts únics de fallada?

    El **balancejador**, la **base de dades** i la **línia**. També cal mirar el que no surt al dibuix: si els dos servidors són al mateix hipervisor, endollats a la mateixa regleta o fan servir el mateix DNS. Ordre d'actuació: el que falla més sovint i costa menys de doblar, que sol ser la línia.

??? example "2. Triar el RAID"
    a) Servidor de base de dades amb quatre discos. b) Arxiu de vídeo amb vuit discos de 18 TB. c) Disc de sistema d'un servidor. d) Memòria temporal que es pot regenerar.

    a) **RAID 10**: moltes escriptures petites. b) **RAID 6**: capacitat de 6 × 18 = 108 TB i aguanta dues fallades. c) **RAID 1**. d) **RAID 0**, sabent que es perdrà. A tots, menys a l'últim, un disc de recanvi i avís quan es degrada: un RAID degradat que ningú mira és un disc sol.

??? example "3. Quòrum entre dos edificis"
    Sis nodes, tres a cada edifici. Es talla la fibra que els uneix. Què passa i com ho arregles?

    La majoria de sis és **quatre**: cap edifici la té i **s'atura tot**, tot i que tots els nodes funcionen. Cal un **testimoni** en un tercer lloc. Amb set vots, l'edifici que el veu en té quatre i continua. Posar el testimoni en un dels dos edificis només canvia quin edifici mana.

??? example "4. Tenir en compte el negoci"
    Una botiga en línia factura 1 500 € per hora, de 9 a 21 h. Ha tingut 6 hores d'aturada aquest any. Li ofereixen un clúster per 9 000 € l'any que les reduiria a 30 minuts. Surt a compte?

    Estalvi: 5,5 h × 1 500 € = 8 250 € **de facturació**; amb un marge del 30 %, 2 475 €. No surt a compte només per això. Abans hi ha opcions més barates: monitoratge, recanvi i procediment. Canviaria la resposta si l'aturada caigués en campanya de Nadal o si hi hagués penalitzacions per contracte.

## Preguntes de repàs

??? question "Quants minuts pot estar aturat a l'any un servei del 99,99 %?"
    Uns 53 minuts.

??? question "Per què un clúster de dos nodes sense testimoni és un problema?"
    Si perden la comunicació, cap té majoria: o s'aturen tots dos o hi ha cervell dividit.

??? question "Tens RAID 1 i un virus et xifra els fitxers. Els recuperes de l'altre disc?"
    No: també hi són xifrats. Cal la còpia de seguretat.

??? question "Dos servidors actiu-actiu treballen al 70 % cadascun. Hi ha alta disponibilitat?"
    No de debò: si en cau un, l'altre necessitaria el 140 %.

??? question "Quina diferència hi ha entre migració en calent i HA?"
    La migració és planificada i no atura la màquina; l'HA respon a una fallada i la reinicia en un altre node.

??? question "El balancejador comprova que el port 443 és obert, però la web dona error 500. Què cal canviar?"
    La comprovació de salut: ha de demanar una pàgina i validar la resposta.

??? question "Cal RPO zero entre dos centres. Quina replicació?"
    Síncrona, i per tant amb una distància curta.

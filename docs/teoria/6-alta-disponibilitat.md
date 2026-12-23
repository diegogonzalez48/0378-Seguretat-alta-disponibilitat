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

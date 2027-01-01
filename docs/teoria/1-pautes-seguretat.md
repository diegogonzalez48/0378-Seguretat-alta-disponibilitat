# 1. Adopció de pautes de seguretat informàtica

!!! abstract "Resultat d'aprenentatge"
    **RA1.** Adopta pautes i pràctiques de tractament segur de la informació, reconeixent les vulnerabilitats d'un sistema informàtic i la necessitat d'assegurar-lo.

    A la pràctica: Guia del laboratori · [A1](../a1-principis.md) i [A2](../a2-criptografia-copies.md).

## 1.1 Fiabilitat, confidencialitat, integritat i disponibilitat

Cap sistema és segur del tot. Per això es parla de **fiabilitat**: la probabilitat que el sistema es comporti com esperem. Un sistema és fiable si manté tres propietats:

| Propietat | Vol dir que | Es trenca quan | Mesura típica |
| --- | --- | --- | --- |
| **Confidencialitat** | Només hi accedeix qui està autoritzat | Algú llegeix nòmines que no li toquen | Permisos, xifratge |
| **Integritat** | La informació és correcta i completa | Es canvia un import sense permís | Resums, signatura, registres |
| **Disponibilitat** | Hi és quan cal | El servidor cau el dia del tancament | Redundància, còpies |

En anglès formen la tríada **CIA**. S'hi afegeixen l'**autenticitat** (és qui diu ser), el **no-repudi** (no pot negar que ho ha fet) i la **traçabilitat** (es pot saber qui ho va fer).

La importància de cada una depèn del cas: en un hospital, la disponibilitat pot salvar vides; en un banc, la integritat és essencial.

## 1.2 Elements vulnerables en el sistema informàtic: programari, maquinari i dades

| Element | Què li pot passar | Es pot substituir? |
| --- | --- | --- |
| **Maquinari** | Avaria, robatori, cop de corrent | Sí, amb diners |
| **Programari** | Errors, programari maliciós, configuració dolenta | Sí, es torna a instal·lar |
| **Dades** | Pèrdua, robatori, alteració | **No**, si no hi ha còpia |

Les **dades** són l'element més valuós. S'hi afegeixen les **comunicacions**, i sobretot les **persones**, que són la via d'entrada més habitual.

## 1.3 Anàlisis de les principals vulnerabilitats d'un sistema informàtic

### Vocabulari

| Terme | Significat | Exemple |
| --- | --- | --- |
| **Actiu** | El que té valor | La base de clients |
| **Vulnerabilitat** | Una debilitat | Servidor sense actualitzar |
| **Amenaça** | El que la pot aprofitar | Un programa de *ransomware* |
| **Impacte** | El mal que faria | Una setmana sense facturar |
| **Risc** | Probabilitat × impacte | Alt |

Sense vulnerabilitat, l'amenaça no té per on entrar. Normalment no podem eliminar les amenaces; el que podem fer és **reduir les vulnerabilitats**.

### Tipus segons l'origen

| Origen | Exemples |
| --- | --- |
| **Disseny** | Protocol que envia la contrasenya sense xifrar |
| **Implementació** | Error de programació |
| **Configuració** | Contrasenya per defecte, ports oberts |
| **Ús** | Contrasenya en un paper, clic en un enllaç |

### Identificació

Cada vulnerabilitat publicada té un codi **CVE** i una puntuació de gravetat **CVSS** de 0 a 10. Una vulnerabilitat de **dia zero** és la que es coneix o s'explota abans que hi hagi correcció.

### Què es fa amb un risc

| Opció | Exemple |
| --- | --- |
| **Reduir-lo** | Actualitzar, posar MFA |
| **Transferir-lo** | Assegurança, proveïdor |
| **Evitar-lo** | Deixar de fer servir el servei |
| **Acceptar-lo** | Per escrit i per qui té autoritat |

## 1.4 Amenaces. Tipus: amenaces físiques i amenaces lògiques

| Físiques | Lògiques |
| --- | --- |
| Incendi, inundació, llamp | Programari maliciós |
| Tall de corrent | Accés no autoritzat |
| Robatori d'un portàtil | Pesca i enginyeria social |
| Avaria d'un disc | Denegació de servei |
| Excés de calor o d'humitat | Errors de programari |

També es classifiquen per la **intenció** (accidentals o deliberades) i per l'**origen** (internes o externes). Les accidentals internes, com esborrar una carpeta per error, són molt freqüents.

### Enginyeria social

Aprofita les persones, no les màquines. Fa servir **urgència**, **autoritat**, **por**, **curiositat** o **ganes d'ajudar**.

| Tècnica | Com arriba |
| --- | --- |
| **Phishing** | Correu |
| **Spear phishing** | Correu personalitzat per a una víctima |
| **Smishing i vishing** | SMS i trucada |
| **Frau del CEO** | Ordre falsa de pagament |
| **Quishing** | Codi QR |
| **Tailgating** | Entrar darrere d'algú sense identificar-se |

La millor defensa és un **procediment**: cap pagament ni contrasenya no es resol per un sol canal. Es verifica trucant a un número que ja teníem.

## 1.5 Seguretat física i ambiental

De res no serveix un bon tallafoc si algú pot endur-se el servidor.

| Risc | Mesura |
| --- | --- |
| Accés | Porta amb control i registre, visites acompanyades |
| Robatori | Ancoratges, disc xifrat, inventari |
| Foc | Detecció, extinció amb gas que no malmet equips |
| Aigua | Terra elevat, sensors, no posar-ho al soterrani |
| Electricitat | SAI, grup electrogen, presa de terra |
| Temperatura | Climatització: l'entrada d'aire recomanada és de 18 a 27 °C |
| Pols i humitat | Filtres, neteja, control d'humitat |
| Desastre a l'edifici | Còpia i sistemes en **un altre lloc** |

## 1.6 Seguretat lògica

És el conjunt de mesures de programari i configuració. Es basa en tres passos:

1. **Identificació**: dius qui ets.
2. **Autenticació**: ho demostres.
3. **Autorització**: el sistema decideix què pots fer.

I tot queda **registrat**.

### 1.6.1 Llistes de control d'accés

Una **llista de control d'accés** (ACL) diu qui pot fer què sobre un recurs.

| Usuari o grup | Carpeta `Comptabilitat` |
| --- | --- |
| Grup Comptabilitat | Llegir i escriure |
| Grup Direcció | Llegir |
| Resta | Cap accés |

Hi ha ACL de **fitxers** i ACL de **xarxa**, que filtren trànsit. Les dues segueixen el **mínim privilegi**: només el que cal, i es donen permisos a **grups**, no a persones.

### 1.6.2 Establiment de polítiques de contrasenyes

| Recomanació actual (NIST SP 800-63B-4, 2025) | Per què |
| --- | --- |
| **Llargues**: millor una frase. Mínim de **15 caràcters** si és l'únic factor, de 8 si n'hi ha un segon | La longitud compta més que els símbols |
| Comprovar que no surtin en llistes filtrades | És el primer que es prova |
| No obligar a canviar-les cada cert temps | Fa que la gent faci `Estiu2026`, `Tardor2026` |
| Canviar-les si hi ha sospita | Aleshores sí |
| Permetre enganxar | Facilita els gestors de contrasenyes |
| **Una de diferent a cada lloc** | Si se'n filtra una, no cauen totes |

Un **gestor de contrasenyes** ho fa possible. L'**autenticació multifactor** afegeix un segon element, i les **claus d'accés** (*passkeys*) substitueixen la contrasenya per una clau criptogràfica que no es pot pescar.

La **biometria** és còmoda i no s'oblida, però **no es pot canviar** si es filtra. Per això es fa servir dins del dispositiu i amb un PIN al darrere. S'hi mesuren dos errors: acceptar qui no toca (FAR) i rebutjar qui sí que toca (FRR).

### 1.6.3 Polítiques d'emmagatzematge

Decideixen **on** es desa cada cosa, **qui** hi té accés, **quant de temps** i **com s'esborra**.

| Classificació | Exemple | On es pot desar |
| --- | --- | --- |
| Pública | Web | A qualsevol lloc |
| Interna | Actes | Servidor de l'empresa |
| Confidencial | Nòmines | Servidor, xifrada i amb accés limitat |

Regles habituals: res important **només** al portàtil, dispositius USB xifrats, i esborrat segur abans de donar un disc.

### 1.6.4 Còpies de seguretat i imatges de suport

| Tipus | Què copia | Per restaurar cal |
| --- | --- | --- |
| **Completa** | Tot | L'última completa |
| **Diferencial** | El que ha canviat des de l'última completa | La completa i l'última diferencial |
| **Incremental** | El que ha canviat des de l'última còpia | La completa i **totes** les incrementals |

Una **imatge** copia el disc o la màquina sencera, i permet tornar a posar en marxa l'equip de pressa.

**Regla 3-2-1**: tres còpies, dos suports diferents, una fora de l'edifici. Avui s'hi afegeix que una sigui **immutable o desconnectada**, perquè el *ransomware* també xifra les còpies que troba.

!!! warning "Una còpia no provada no és una còpia"
    S'ha de restaurar de tant en tant i comprovar que les dades són bones. RAID **no** és una còpia: si esborres un fitxer, s'esborra a tots els discos.

### 1.6.5 Mitjans d'emmagatzematge

| Mitjà | A favor | En contra |
| --- | --- | --- |
| **Disc dur** | Barat per TB | Fràgil als cops |
| **SSD** | Ràpid | Pot perdre dades si passa molt de temps sense corrent |
| **NAS** | Compartit, amb RAID | Accessible des de la xarxa: també per a un atacant |
| **Cinta LTO** | Barata i desconnectada, dura dècades | Lenta, cal un lector |
| **Núvol** | Fora de l'edifici | Cost de recuperació, dependència, cal xifrar |

## 1.7 Anàlisi forense en sistemes informàtics

L'**anàlisi forense** esbrina què ha passat després d'un incident, sense alterar les proves.

| Fase | Què es fa |
| --- | --- |
| 1. **Identificar** | Quins equips estan afectats |
| 2. **Adquirir** | Copiar memòria i disc bit a bit |
| 3. **Preservar** | Calcular el resum i guardar l'original |
| 4. **Analitzar** | Sempre sobre la còpia |
| 5. **Informar** | Què, quan, com i què cal canviar |

Dues idees clau: primer es recull **el que desapareix abans** (la memòria), i la **cadena de custòdia** apunta qui ha tingut cada prova. Es treballa a fons a 2n, al mòdul C038.

## Complements

### Tècniques criptogràfiques

| Tècnica | Claus | Serveix per a | Exemples |
| --- | --- | --- | --- |
| **Resum** (*hash*) | Cap | Comprovar la integritat | SHA-256 |
| **Simètrica** | Una de compartida | Xifrar moltes dades, de pressa | AES |
| **Asimètrica** | Un parell: pública i privada | Intercanviar claus i signar | RSA, corbes el·líptiques |

- Per **xifrar** un missatge a la Berta, fas servir la clau **pública** de la Berta. Només ella el pot obrir.
- Per **signar**, fas servir la teva clau **privada**. Tothom ho pot comprovar amb la teva pública.

A la pràctica es combinen: l'asimètrica passa una clau simètrica i aquesta xifra les dades. Així funciona HTTPS.

Un **resum no és un xifratge**: no es pot tornar enrere.

### Per què cal un pla de protecció del perímetre

Un equip connectat a Internet rep intents d'accés en pocs minuts, fets per programes automàtics. No cal ser important per ser atacat: n'hi ha prou amb ser **vulnerable i visible**. El pla decideix què s'exposa, què queda a dins i com es vigila. Es desenvolupa al [bloc 3](3-acces-remot.md).

## Aprofundiment

### Analitzar riscos amb números senzills

Una acadèmia de 12 persones. Probabilitat i impacte van d'1 a 5, i el risc és el producte:

| Actiu | Amenaça i vulnerabilitat | Prob. | Imp. | Risc | Tractament | Risc després |
| --- | --- | :-: | :-: | :-: | --- | :-: |
| Expedients d'alumnes | *Ransomware*; còpia en un disc sempre connectat | 4 | 5 | **20** | Reduir: còpia desconnectada i provada | 8 |
| Correu | Pesca; sense segon factor | 5 | 4 | **20** | Reduir: MFA per a tothom | 8 |
| Portàtils | Robatori; disc sense xifrar | 3 | 4 | **12** | Reduir: xifratge | 3 |
| Servidor | Tall de corrent; sense SAI | 3 | 3 | **9** | Reduir: SAI | 3 |
| Web informativa | Caiguda del proveïdor | 2 | 2 | **4** | **Acceptar**, per escrit | 4 |

La taula serveix per **ordenar la feina**: es comença pels 20. El que queda després de les mesures és el **risc residual**, i l'accepta la direcció, no el tècnic. Els números són una estimació: el valor és la discussió que obliguen a tenir.

### Un resum, a la pràctica

Dos fitxers que només es diferencien en una xifra:

```text
«Pagar 100 euros a la Berta»  →  289d645b4d53ad4f…
«Pagar 900 euros a la Berta»  →  9aba28093c7ddcec…
```

El resum canvia **del tot**, no una mica. Per això serveix per detectar qualsevol modificació, i per això no es pot endevinar el contingut a partir del resum.

### Signar no és xifrar

[![Per xifrar es fa servir la clau pública de qui rep; per signar, la privada de qui signa](../assets/images/claus-publica-privada.svg){ width="800" loading=lazy }](../assets/images/claus-publica-privada.svg)

En Pau signa el primer fitxer. L'Ivet el comprova; després, algú canvia el 100 per un 900:

```text
$ gpg --verify pagament.asc pagament.txt
gpg: Good signature from "pau <pau@example.com>"

$ gpg --verify pagament.asc pagament-modificat.txt
gpg: BAD signature from "pau <pau@example.com>"
```

| Vull… | Faig servir | Clau |
| --- | --- | --- |
| Que només l'Ivet ho llegeixi | Xifrar | **Pública** de l'Ivet |
| Que se sàpiga que ho he escrit jo | Signar | La meva **privada** |
| Totes dues coses | Signar i xifrar | Les dues |

Un document signat es pot llegir. Un de xifrat sense signar no diu qui l'ha enviat.

### Per què es combinen els dos tipus de xifratge

Mesurat en un ordinador corrent:

| Operació | Velocitat |
| --- | --- |
| AES-256 (simètrica) | Uns 8 900 MB per segon |
| Signatura RSA de 3 072 bits | 1 117 operacions per segon, sobre un bloc de menys de 400 bytes |

Xifrar una pel·lícula amb RSA seria inviable. Per això l'asimètrica només s'encarrega de **la clau**, i la simètrica, de **les dades**. Quan GPG xifra per a l'Ivet, el fitxer conté dues coses: una clau d'un sol ús xifrada amb la pública de l'Ivet, i el document xifrat amb aquesta clau.

### Còpies que només desen el que canvia

Un repositori amb **restic**: un fitxer de 38 MB i 200 fitxers petits (sortides reals).

| Còpia | Què ha canviat | Espai afegit |
| --- | --- | --- |
| 1a | Tot és nou | 38,2 MiB |
| 2a | Una línia en un fitxer | **70 KiB** |
| 3a | S'hi afegeix una **còpia sencera** de la carpeta | **70 KiB** |

La tercera sorprèn: són 38 MB més, però el programa reconeix blocs que **ja té** i no els torna a desar. És la **deduplicació**. Cada instantània es veu com una còpia completa, i no cal cadena d'incrementals per restaurar.

I la prova que de debò importa:

```text
$ restic restore 16e6f061 --target /tmp/prova
Summary: Restored 202 files/dirs (38.149 MiB) in 0:00
$ restic check --read-data          # després d'espatllar un byte expressament
Fatal: repository contains errors
```

`check --read-data` llegeix **totes** les dades. Una còpia pot fallar en silenci: s'ha de comprovar periòdicament, no el dia que fa falta.

### Quant ocupa cada estratègia

500 GB de dades, 20 GB nous cada dia, una completa el diumenge i quatre setmanes de conservació:

| | Per setmana | 4 setmanes | Per restaurar dissabte |
| --- | --- | --- | --- |
| **Completa diària** | 7 × 500 = 3 500 GB | 14 000 GB | 1 còpia |
| **Diferencial** | 500 + (20 + 40 + … + 120) = 920 GB | 3 680 GB | 2 còpies |
| **Incremental** | 500 + 6 × 20 = 620 GB | 2 480 GB | 7 còpies |

També compta el **temps**: 2 TB per una xarxa d'1 Gbit/s (uns 110 MB/s reals) triguen **5 hores**. Si la nit en té sis, amb 3 TB ja no hi cap.

### Un correu de pesca, desmuntat

> **De:** Suport TIC &lt;suport@empresa-ajuda.example&gt;
> **Assumpte:** URGENT: el teu compte es tancarà avui
> Benvolgut usuari, hem detectat un accés no autoritzat. Verifica la teva contrasenya **abans de les 14 h** o perdràs els teus correus: *empresa.example/verifica*

| Senyal | On |
| --- | --- |
| **Urgència** i **por** | «avui», «perdràs» |
| Domini semblant, no igual | `empresa-ajuda.example` |
| Salutació genèrica | «Benvolgut usuari» |
| Demana la contrasenya | Cap servei seriós ho fa |
| L'enllaç visible pot no ser el real | Passar-hi el ratolí per sobre |

Els textos fets amb IA ja no tenen faltes d'ortografia: **escriure bé ja no és cap garantia**. Compten l'adreça, el que demanen i si ho podem confirmar per un altre camí.

## Exercicis resolts

??? example "1. Quina propietat falla?"
    a) Un alumne canvia la seva nota. b) El web cau el dia de la matrícula. c) Es perd un USB amb llistes de classe. d) Algú envia un correu fent-se passar per la directora.

    a) **Integritat**. b) **Disponibilitat**. c) **Confidencialitat**; i també disponibilitat, si no n'hi havia cap altra còpia. d) **Autenticitat**.

??? example "2. La còpia compleix 3-2-1?"
    Una empresa té els fitxers al servidor, una còpia cada nit en un NAS de la mateixa sala i una altra en un disc USB que sempre hi està connectat.

    Hi ha **tres** còpies i dos suports, però **cap és fora** ni desconnectada. Un incendi o un *ransomware* se les emporta totes. Correcció mínima: dos discos USB que es van alternant, amb un sempre a fora, o una còpia al núvol xifrada i immutable. I una prova de restauració cada trimestre.

??? example "3. Llegir una ACL"
    Carpeta `Notes`: Professorat, lectura i escriptura; Secretaria, lectura; Alumnat, sense accés. En Marc és professor en pràctiques i consta al grup Alumnat i al grup Professorat. Què passa?

    Depèn del sistema: si «sense accés» vol dir que **no hi surt**, entra com a professor. Si és una **denegació explícita**, a Windows la denegació guanya i no pot entrar. La solució bona no és tocar la carpeta, sinó treure'l del grup que no li toca.

??? example "4. Un SAI per al servidor"
    El servidor i el commutador gasten 900 W. Quin SAI i quant aguanta amb una bateria de 1 800 Wh?

    Amb un factor de potència de 0,9: 900 / 0,9 = 1 000 VA; amb un 30 % de marge, **1 300 VA** o el model següent. Durada: 1 800 × 0,9 (rendiment) / 900 = 1,8 h en teoria, i menys a mesura que la bateria envelleix. No cal que duri hores: ha de donar temps d'**apagar ordenadament**, i això s'ha d'automatitzar i provar.

## Preguntes de repàs

??? question "Un disc s'espatlla i no hi ha còpia. Quina propietat s'ha perdut?"
    La disponibilitat. Les dades no s'han filtrat ni alterat: senzillament no hi són.

??? question "Amenaça o vulnerabilitat: un servidor sense actualitzar?"
    Vulnerabilitat. L'amenaça és el programa o la persona que ho pot aprofitar.

??? question "Es fa una còpia completa diumenge i una incremental cada nit. Dijous al matí falla el disc. Què cal?"
    La completa i les incrementals de dilluns, dimarts i dimecres, en ordre.

??? question "Vols enviar un fitxer xifrat a l'Ivet. Quina clau fas servir?"
    La clau pública de l'Ivet.

??? question "Per què ja no es recomana canviar la contrasenya cada tres mesos?"
    Perquè la gent fa variacions previsibles. És millor que sigui llarga, única i amb segon factor, i canviar-la si hi ha sospita.

??? question "Per què la biometria no pot ser l'únic factor?"
    Perquè si es filtra no es pot canviar, i cal una alternativa quan falla.

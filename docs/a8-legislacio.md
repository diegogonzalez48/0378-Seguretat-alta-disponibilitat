# A8 · Legislació i normes de seguretat

> **RA7.** Reconeix la legislació i normativa sobre seguretat i protecció de dades valorant-ne la seva importància.

!!! abstract "A8 · Legislació i normes de seguretat (3 h, setmanes 27–28)"
    - **Pt8** Figures del RGPD a `empresa.lab`, registre d'activitats d'un tractament, resposta a un exercici
      del dret d'accés i relació de les mesures del curs amb l'ENS i la ISO/IEC 27001.
    - **Q8** Qüestionari de legislació.
    - **Pe3** Prova individual del RA6 i el RA7 (setmana 28).

!!! example "El cas"
    `empresa.lab` guarda les dades dels clients de la botiga en línia i les nòmines dels treballadors. Un client
    escriu demanant quines dades seves té l'empresa. I la web fa servir galetes d'analítica.

!!! note "Aquesta pàgina no és assessorament jurídic"
    Resumeix la normativa per a un tècnic de sistemes. Davant d'un cas real, consulta el delegat de protecció de
    dades de l'organització o l'autoritat de control.

## 1. Protecció de dades personals

| Norma | Àmbit |
| --- | --- |
| **Reglament (UE) 2016/679 (RGPD)** | Tota la UE, d'aplicació directa |
| **Llei orgànica 3/2018 (LOPDGDD)** | Espanya: concreta el RGPD i afegeix drets digitals |
| Autoritats de control | [AEPD](https://www.aepd.es/) i, a Catalunya per al sector públic, l'[APDCAT](https://apdcat.gencat.cat/ca/inici/) |

**Dada personal**: qualsevol informació d'una persona identificada o identificable (nom, DNI, correu, IP, imatge,
veu). Les **categories especials** (salut, biometria, ideologia…) tenen més protecció.

Principis del tractament: licitud, lleialtat i transparència; limitació de la finalitat; **minimització**;
exactitud; limitació del termini de conservació; **integritat i confidencialitat** (aquí entra tot el mòdul); i
responsabilitat proactiva (poder demostrar que es compleix).

## 2. Control d'accés a la informació personal

El RGPD (art. 32) obliga a aplicar mesures tècniques i organitzatives adequades al risc: xifratge i
seudonimització, confidencialitat, integritat, disponibilitat i capacitat de restaurar-la, i proves periòdiques.
És a dir, el que has fet a l'A1–A7:

| Mesura del curs | Què compleix |
| --- | --- |
| Contrasenyes, MFA, mínim privilegi (A1) | Només hi accedeix qui ho necessita |
| Xifratge de disc i de correu (A2) | Confidencialitat si es perd l'equip o s'intercepta |
| Còpies 3-2-1 provades (A2) i alta disponibilitat (A7) | Disponibilitat i restauració |
| Registres del tallafocs i del proxy (A5, A6) | Traçabilitat (però són dades personals: termini i accés limitats) |

Una **bretxa de seguretat** que afecti dades personals s'ha de notificar a l'autoritat de control **en 72 hores**
i, si el risc és alt, també a les persones afectades.

## 3. Figures

| Figura | Qui és a `empresa.lab` |
| --- | --- |
| **Interessat** | El client o el treballador de qui són les dades |
| **Responsable del tractament** | `empresa.lab`, que decideix per a què i com es tracten |
| **Encarregat del tractament** | Qui tracta dades per compte de l'empresa: el proveïdor de núvol, la gestoria de nòmines (cal un contracte) |
| **Delegat de protecció de dades (DPD)** | Obligatori a les administracions i en alguns casos (tractament a gran escala); assessora i supervisa |
| Autoritat de control | AEPD / APDCAT |

El responsable porta un **registre d'activitats de tractament** (finalitat, categories de dades i d'interessats,
destinataris, terminis, mesures de seguretat) i, si el risc és alt, fa una **avaluació d'impacte**.

## 4. Drets de les persones

| Dret | Què pot demanar l'interessat |
| --- | --- |
| **Accés** | Saber si es tracten les seves dades, quines, per a què i obtenir-ne còpia |
| Rectificació | Corregir les inexactes |
| Supressió («oblit») | Que s'esborrin quan ja no calen o retira el consentiment |
| Oposició | Que no es tractin per a una finalitat (p. ex. publicitat) |
| Limitació | Que es conservin però no es facin servir mentre es resol una reclamació |
| Portabilitat | Rebre-les en un format estructurat per endur-se-les a un altre servei |

Termini de resposta: **un mes** (ampliable dos mesos més en casos complexos), de manera gratuïta i comprovant la
identitat de qui ho demana.

## 5. Societat de la informació i comerç electrònic

- **Llei 34/2002 (LSSI)**: obligacions dels llocs web que fan activitat econòmica (dades de l'empresa visibles),
  comunicacions comercials per correu (cal consentiment previ i opció de baixa) i **galetes** (cal consentiment
  per a les que no són tècniques; el bàner ha de permetre rebutjar-les tan fàcilment com acceptar-les).
- **eIDAS 2** (Reglament (UE) 2024/1183): identificació i signatura electròniques a la UE i la futura cartera
  europea d'identitat digital. A Catalunya, l'**idCAT** (A2).

## 6. Normes de gestió de la seguretat de la informació

| Norma | Què és |
| --- | --- |
| **ISO/IEC 27001:2022** | Requisits d'un **SGSI** (sistema de gestió de la seguretat de la informació), certificable. Cicle PDCA: planificar, fer, verificar, actuar |
| ISO/IEC 27002:2022 | Catàleg de 93 controls agrupats en organitzatius, de persones, físics i tecnològics |
| **Esquema Nacional de Seguretat** (RD 311/2022) | Obligatori per a les administracions públiques i els seus proveïdors; categories bàsica, mitjana i alta |
| **Directiva NIS2** (UE 2022/2555) | Obligacions de ciberseguretat per a sectors essencials i importants. Espanya encara no l'ha transposat: hi ha l'avantprojecte de Llei de coordinació i governança de la ciberseguretat i continua vigent el RDL 12/2018 (NIS1) |
| Reglament de ciberresiliència (UE) 2024/2847 | Requisits de seguretat per als productes amb elements digitals venuts a la UE |

## 7. Conèixer i respectar la normativa

- Propietat intel·lectual: el programari està protegit (RDL 1/1996); fes servir llicències vàlides o
  programari lliure ([OSI](https://opensource.org/)) i respecta les llicències dels continguts
  ([Creative Commons](https://creativecommons.org/)).
- Les eines d'aquest mòdul fora del laboratori i sense autorització poden ser delicte (Codi penal, arts.
  197 bis, 197 ter i 264). A C038 ho estudiaràs a fons, amb els acords d'abast d'una auditoria.
- Un tècnic de sistemes veu dades que no són seves (correus, fitxers, registres): deure de confidencialitat.

## 8. Comprovació

**Pt8:** taula de figures del RGPD a `empresa.lab`; registre d'activitats del tractament «clients de la botiga»;
resposta a una sol·licitud de dret d'accés (què s'hi inclou, termini, com es verifica la identitat); revisió del
bàner de galetes d'una web real; taula que relaciona deu mesures del curs amb controls de la ISO/IEC 27002 o de
l'ENS.

## Autoavaluació

??? question "La gestoria que fa les nòmines de l'empresa, quina figura és?"
    Encarregada del tractament: tracta les dades per compte de l'empresa i cal un contracte d'encàrrec.

??? question "Quin termini té l'empresa per respondre un exercici del dret d'accés?"
    Un mes, ampliable dos mesos més en casos complexos, informant-ne l'interessat.

??? question "En quin termini s'ha de notificar una bretxa de dades personals a l'autoritat?"
    En 72 hores des que se'n té coneixement.

??? question "Quina diferència hi ha entre la ISO/IEC 27001 i l'ENS?"
    La ISO/IEC 27001 és una norma internacional voluntària i certificable; l'ENS és obligatori per al sector públic
    espanyol i els seus proveïdors.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 7a* Descriu la legislació sobre protecció de dades de caràcter personal (RGPD i LOPDGDD). | 1 |
| 7b Determina la necessitat de controlar l'accés a la informació personal emmagatzemada. | 2 |
| 7c Identifica les figures legals que intervenen en el tractament i manteniment dels fitxers de dades. | 3 |
| 7d Contrasta el deure de posar a disposició de les persones les dades personals que els concerneixen. | 4 |
| 7e Descriu la legislació actual sobre els serveis de la societat de la informació i del comerç electrònic. | 5 |
| 7f* Contrasta les normes sobre gestió de seguretat de la informació (ISO/IEC 27001:2022, ENS). | 6 |
| 7g Comprèn la necessitat de conèixer i respectar la normativa legal aplicable. | 7 |

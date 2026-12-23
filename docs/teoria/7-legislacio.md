# 7. Legislació i normes de seguretat

!!! abstract "Resultat d'aprenentatge"
    **RA7.** Reconeix la legislació i normativa sobre seguretat i protecció de dades valorant-ne la seva importància.

    A la pràctica: [Guia del laboratori · A8](../a8-legislacio.md).

!!! note "Orientació, no assessorament"
    Aquesta pàgina resumeix les normes per entendre què demanen a qui administra sistemes. Les lleis canvien: en un cas real, consulta el text vigent i un professional.

## 7.1 Legislació sobre protecció de dades

### Per què existeix

La protecció de dades és un **dret fonamental** (article 8 de la Carta de Drets Fonamentals de la UE). Protegeix les **persones**, no les dades.

| Norma | Àmbit |
| --- | --- |
| **RGPD** (Reglament UE 2016/679) | Tota la UE, d'aplicació directa des del 25/5/2018 |
| **LOPDGDD** (Llei orgànica 3/2018) | Espanya: complementa el RGPD i afegeix drets digitals |

### Conceptes

| Terme | Significat | Exemple |
| --- | --- | --- |
| **Dada personal** | Informació sobre una persona identificada o identificable | Nom, DNI, matrícula, adreça IP |
| **Categories especials** | Salut, biometria per identificar, religió, ideologia, orientació sexual, afiliació sindical, origen ètnic | Baixa mèdica |
| **Tractament** | Qualsevol operació | Recollir, consultar, esborrar |
| **Pseudonimitzar** | Substituir identificadors per codis reversibles | Continua sent dada personal |
| **Anonimitzar** | No es pot tornar a saber qui és | Ja no és dada personal |

### Figures

| Figura | Qui és | Exemple |
| --- | --- | --- |
| **Interessat** | La persona a qui pertanyen les dades | L'alumna |
| **Responsable** | Decideix per a què i com es tracten | L'escola |
| **Encarregat** | Les tracta per compte del responsable, amb contracte | L'empresa que allotja el servidor |
| **Delegat de protecció de dades** (DPD) | Assessora i supervisa | Obligatori a l'administració i en alguns casos més |
| **Autoritat de control** | Vigila i sanciona | **APDCAT** (sector públic català), **AEPD** (la resta) |

Un tècnic extern que accedeix a les dades d'un client treballa com a **encarregat**: cal contracte.

### Principis (article 5)

| Principi | A la pràctica |
| --- | --- |
| **Licitud, lleialtat i transparència** | Tenir una base legal i explicar-ho |
| **Limitació de la finalitat** | No fer-les servir per a una altra cosa |
| **Minimització** | Només les necessàries |
| **Exactitud** | Corregir-les |
| **Limitació del termini** | Esborrar-les quan ja no calen |
| **Integritat i confidencialitat** | Protegir-les |
| **Responsabilitat proactiva** | Poder demostrar que es compleix |

### Bases legals (article 6)

Consentiment, contracte, obligació legal, interessos vitals, missió d'interès públic i interès legítim. El consentiment **no és** l'única ni sempre la millor. Ha de ser lliure, específic, informat i inequívoc: una casella ja marcada no serveix.

A Espanya, un menor pot consentir per si mateix a partir dels **14 anys**.

### Drets de les persones

| Dret | Permet |
| --- | --- |
| **Accés** | Saber quines dades tenen i obtenir-ne una còpia |
| **Rectificació** | Corregir-les |
| **Supressió** | Esborrar-les, amb excepcions |
| **Limitació** | Congelar-ne l'ús |
| **Portabilitat** | Endur-se-les en un format habitual |
| **Oposició** | Que deixin de tractar-les |
| **Decisions automatitzades** | No quedar sotmès només a un algorisme en decisions importants |

El termini general de resposta és d'**un mes**. És gratuït.

### Obligacions de l'organització

- **Registre d'activitats** de tractament.
- **Seguretat** adequada al risc (article 32): xifratge, còpies, control d'accés, proves.
- **Protecció des del disseny i per defecte**.
- **Avaluació d'impacte** (AIPD) si el risc és alt.
- **Notificar bretxes** a l'autoritat en **72 hores** si hi ha risc per a les persones, i a les persones afectades si el risc és **alt**.
- Garanties per a **transferències** fora de l'Espai Econòmic Europeu.

### Sancions

Fins a **20 milions d'euros o el 4 %** de la facturació mundial anual, la quantitat més alta. A més del dany a la reputació i les indemnitzacions.

### Drets digitals a la feina

La LOPDGDD reconeix el dret a la **desconnexió digital** i a la intimitat davant de dispositius, càmeres i geolocalització. L'empresa pot controlar l'ús dels equips, però ha de **fixar criteris** i **informar-ne** abans.

### Què vol dir per a qui administra sistemes

| Obligació | Mesura tècnica |
| --- | --- |
| Confidencialitat | Permisos, xifratge, MFA |
| Poder-ho demostrar | Registres i documentació |
| Atendre drets | Saber on són les dades i poder-les exportar o esborrar |
| Termini | Esborrat automàtic, també a les còpies segons la política |
| Bretxes | Detecció i procediment escrit |

## 7.2 Legislació sobre els serveis de la societat de la informació i el correu electrònic

La **LSSI** (Llei 34/2002) regula l'activitat econòmica a Internet: botigues, webs amb publicitat i serveis en línia.

### Obligacions del titular d'un web

| Obligació | Contingut |
| --- | --- |
| **Informació general** (avís legal) | Nom o raó social, NIF, adreça, contacte, dades registrals |
| **Preus** | Clars, amb impostos i enviament |
| **Contractació** | Passos, idioma, condicions i **confirmació** de la comanda |
| **Galetes** | Informar i demanar consentiment |

### Correu comercial

- Cal **consentiment previ**, tret que ja siguis client i sigui sobre productes semblants.
- Ha de quedar clar qui l'envia.
- Una manera **senzilla i gratuïta** de donar-se de baixa a cada missatge.

Enviar a molts destinataris amb les adreces **a la vista** és una bretxa de dades: es fa servir la còpia oculta o una eina d'enviament.

### Galetes

| Tipus | Consentiment |
| --- | --- |
| Tècniques: sessió, cistella, idioma triat | No |
| Analítiques, publicitàries i de seguiment | **Sí, abans** d'instal·lar-les |

**Rebutjar** ha de ser tan fàcil com acceptar.

### Responsabilitat dels intermediaris

Un proveïdor d'allotjament no respon del contingut dels usuaris si no sap que és il·lícit; quan ho sap, ha d'actuar. El **Reglament de serveis digitals** (UE 2022/2065) ha ampliat i harmonitzat aquestes obligacions.

### Comerç electrònic

La compra a distància dona, en general, **14 dies naturals** per desistir sense donar motius. Hi ha excepcions, com el contingut digital que ja s'ha començat a descarregar amb consentiment.

### Identificació i signatura

El reglament **eIDAS** regula la signatura electrònica a la UE:

| Tipus | Valor |
| --- | --- |
| Simple | Poc: un nom al final d'un correu |
| Avançada | Vinculada a la persona i detecta canvis |
| **Qualificada** | Equivalent a la manuscrita |

## Complements

### Normes de gestió de la seguretat

Una **llei** obliga; una **norma tècnica** és voluntària, tret que un contracte o una llei l'exigeixi.

| | **ISO/IEC 27001:2022** | **ENS** (RD 311/2022) | **NIS2** (UE 2022/2555) |
| --- | --- | --- | --- |
| Què és | Norma internacional certificable | Norma legal | Directiva europea |
| Qui | Qui vulgui | Sector públic i els seus proveïdors | Entitats essencials i importants |
| Idea | Sistema de gestió i millora contínua | Mesures segons la categoria: bàsica, mitjana o alta | Gestió de riscos, notificació i responsabilitat de la direcció |

La **27002** explica com aplicar els controls de la 27001. A desembre de 2026, Espanya encara no ha publicat la llei que transposa NIS2: cal comprovar-ne l'estat.

La ISO 27001 segueix el cicle **PDCA**: planificar, fer, comprovar i actuar. No certifica que l'empresa sigui segura, sinó que **gestiona** la seguretat.

### Delictes informàtics

| Conducta | Codi penal |
| --- | --- |
| Accedir a un sistema sense autorització | Article 197 bis |
| Descobrir secrets, interceptar comunicacions | Article 197 |
| Danyar o esborrar dades | Article 264 |
| Bloquejar un sistema | Article 264 bis |
| Estafa informàtica | Article 249 |

«Només volia provar-ho» no és una excusa: l'accés sense permís ja és delicte.

### Altres normes que trobaràs

| Tema | Norma |
| --- | --- |
| Propietat intel·lectual i programari | Text refós de la Llei de propietat intel·lectual |
| Seguretat dels productes digitals | Reglament de ciberresiliència (UE) 2024/2847 |
| Intel·ligència artificial | Reglament (UE) 2024/1689 |

## Preguntes de repàs

??? question "Una adreça IP és una dada personal?"
    Pot ser-ho: permet identificar una persona amb ajuda de l'operador. Els registres s'han de tractar com a dades personals.

??? question "L'escola té el servidor en una empresa externa. Qui és el responsable i qui l'encarregat?"
    L'escola és la responsable; l'empresa, l'encarregada, amb contracte.

??? question "Es perd un portàtil amb dades de clients, amb el disc xifrat. S'ha de notificar?"
    Cal analitzar-ho i documentar-ho. Si el xifratge és robust i la clau no s'ha perdut, el risc pot ser improbable i no caldria notificar-ho.

??? question "Has enviat un correu a 300 clients amb totes les adreces a la vista. Què ha passat?"
    Una bretxa de confidencialitat. S'ha d'avisar internament de seguida per valorar-la.

??? question "Puc posar una casella ja marcada per rebre publicitat?"
    No. El consentiment exigeix una acció clara.

??? question "Tenir la ISO 27001 vol dir que no et poden atacar?"
    No. Certifica que hi ha un sistema per gestionar la seguretat i millorar-la.

??? question "Un client demana totes les seves dades. Quant de temps tens?"
    Un mes, en general.

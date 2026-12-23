# 2. Implantació de mecanismes de seguretat activa

!!! abstract "Resultat d'aprenentatge"
    **RA2.** Implanta mecanismes de seguretat activa, seleccionant i executant contramesures davant d'amenaces o atacs al sistema.

    A la pràctica: [Guia del laboratori · A3](../a3-seguretat-activa.md).

La **seguretat activa** intenta evitar que passi l'incident (antivirus, tallafoc, contrasenyes). La **passiva** en redueix les conseqüències (còpies, SAI). Calen totes dues.

## 2.1 Atacs i contramesures en sistemes personals

### 2.1.1 Classificació dels atacs

Segons el que fan amb la informació:

| Tipus | Què fa | Propietat afectada |
| --- | --- | --- |
| **Interrupció** | Impedeix l'accés | Disponibilitat |
| **Intercepció** | Llegeix sense permís | Confidencialitat |
| **Modificació** | Canvia el contingut | Integritat |
| **Fabricació** | Crea informació falsa | Autenticitat |

La intercepció és un atac **passiu**; les altres tres són **actives**.

### 2.1.2 Anatomia d'atacs i anàlisi de programari maliciós

#### Etapes d'un atac

1. **Reconeixement**: buscar informació.
2. **Accés inicial**: un correu, una contrasenya robada, un servei vulnerable.
3. **Execució** i **persistència**: quedar-s'hi després d'un reinici.
4. **Escalada**: aconseguir més permisos.
5. **Moviment lateral**: passar a altres equips.
6. **Objectiu**: robar, xifrar, espiar.

Hi ha una oportunitat de defensa a cada etapa. **MITRE ATT&CK** és el catàleg de tècniques que es fa servir per descriure-les.

#### Tipus de programari maliciós

| Tipus | Característica |
| --- | --- |
| **Virus** | S'enganxa a un fitxer i necessita que algú l'executi |
| **Cuc** | Es propaga sol per la xarxa |
| **Troià** | Sembla útil, però amaga una altra cosa |
| **Ransomware** | Xifra i demana un rescat; sovint també roba les dades |
| **Programari espia** | Recull informació; el *keylogger* registra les tecles |
| ***Rootkit*** | S'amaga del sistema operatiu |
| **Porta del darrere** | Permet tornar a entrar |
| ***Infostealer*** | Roba contrasenyes i galetes del navegador |
| **Xarxa de zombis** (*botnet*) | Molts equips controlats a distància |
| **Sense fitxers** | Viu a la memòria i fa servir eines del mateix sistema |

#### Com s'analitza

| | Estàtica | Dinàmica |
| --- | --- | --- |
| Què es fa | Mirar el fitxer sense executar-lo | Executar-lo i observar |
| On | Qualsevol equip preparat | **Màquina aïllada**, sense xarxa i amb instantània |
| Què se n'obté | Resum, text, signatura | Processos, fitxers i connexions |

!!! danger "Mai a l'equip de treball"
    El programari maliciós només s'obre en una màquina virtual aïllada. Per practicar, el fitxer de prova **EICAR** fa saltar l'antivirus i és inofensiu.

### 2.1.3 Eines preventives: instal·lació i configuració

| Eina | Funció |
| --- | --- |
| **Antimalware** amb protecció en temps real | Bloqueja abans d'executar |
| **Tallafoc personal** | Controla connexions |
| **Control d'aplicacions** | Només s'executa el que és a la llista |
| **Filtre de correu i de navegació** | Atura enllaços i fitxers |
| **Xifratge de disc** | Protegeix un portàtil robat |
| **Compte sense privilegis** | Limita el dany |

Els antivirus detecten per **signatura** (coneixen el fitxer), per **heurística** (sembla sospitós) i per **comportament** (fa coses sospitoses).

En instal·lar-ne un: un de sol per equip, actualitzacions automàtiques, protecció contra la manipulació activada, exclusions mínimes i avisos centralitzats.

### 2.1.4 Eines pal·liatives: instal·lació i configuració

Actuen **quan ja ha passat**.

| Eina | Quan |
| --- | --- |
| Escàner a demanda | Sospita |
| Escàner des d'un suport d'arrencada | El sistema no és de fiar |
| Quarantena | S'aïlla el fitxer per si és un fals positiu |
| Aïllament de l'equip (EDR) | Es talla la xarxa mantenint el control |
| **Restauració** o reinstal·lació | No es pot garantir la neteja |

Procediment davant d'una infecció: **aïllar de la xarxa**, avisar, conservar les proves, identificar, netejar o reinstal·lar, canviar contrasenyes **des d'un altre equip**, restaurar dades i buscar per on va entrar.

### 2.1.5 Actualització de sistemes i aplicacions

La majoria d'atacs automàtics aprofiten errors que **ja tenien correcció**.

- Automàtiques als equips d'usuari; planificades i provades als servidors.
- També el navegador, els complements, el microprogramari i els encaminadors.
- Programari **sense suport**: es retira o s'aïlla.

#### Comprovar l'origen

1. Baixar-lo del web oficial o del repositori.
2. Comparar el **resum** SHA-256.
3. Verificar la **signatura**.

El resum demostra que el fitxer no s'ha fet malbé; si el resum i el fitxer són al mateix lloc compromès, no demostra res més. La signatura, sí: diu **qui** l'ha publicat.

### 2.1.6 Seguretat en la connexió a xarxes públiques

En una Wi-Fi de cafeteria no saps qui la gestiona ni qui hi ha connectat.

- HTTPS a tot arreu i **no acceptar mai** avisos de certificat.
- VPN de l'empresa per a la feina.
- Perfil de xarxa «pública»: sense compartir carpetes.
- Esborrar la xarxa després i desactivar la connexió automàtica.
- Millor compartir la connexió del mòbil.

La signatura, el xifratge i els **certificats digitals** permeten treballar sobre una xarxa insegura: encara que algú escolti, no ho entén ni ho pot canviar sense que es noti.

### 2.1.7 Pautes i pràctiques segures

| Fes | No facis |
| --- | --- |
| Bloqueja la pantalla quan t'aixequis | Deixar la sessió oberta |
| Gestor de contrasenyes i MFA | Repetir contrasenyes |
| Comprova l'adreça abans d'entrar | Clicar enllaços d'un correu urgent |
| Avisa si t'has equivocat | Amagar-ho |
| Compte normal per al dia a dia | Navegar com a administrador |

Que la gent **avisi sense por** és una de les millors mesures de detecció.

## 2.2 Seguretat en la xarxa corporativa

### 2.2.1 Monitoratge del trànsit en xarxes

No es pot protegir el que no es veu.

| Font | Què dona |
| --- | --- |
| **Captura de paquets** (Wireshark) | Tot el detall, molt volum |
| **Flux** (NetFlow, IPFIX) | Qui parla amb qui, quant i quan |
| **SNMP** | Estat i consum dels equips |
| **Registres** | Què han fet els serveis |

Primer cal conèixer el trànsit **normal**; després, el que se'n desvia crida l'atenció.

Un **SIEM** centralitza i relaciona registres de molts equips: un intent fallit no és res, però cent en deu equips diferents, sí.

#### Detecció d'intrusions

| | IDS | IPS |
| --- | --- | --- |
| Fa | Avisa | Avisa i bloqueja |
| Posició | Rep una còpia | Enmig del trànsit |
| Si s'equivoca | Alerta falsa | **Talla un servei** |

Segons on són: de **xarxa** (NIDS) o d'**equip** (HIDS). Segons com detecten: per **signatures** o per **anomalies**.

### 2.2.2 Seguretat en els protocols de comunicacions sense fils

| Protocol | Es pot fer servir? |
| --- | --- |
| Oberta | Només per a convidats, aïllada |
| **WEP** | No: es trenca en minuts |
| **WPA** (TKIP) | No |
| **WPA2** (AES) | Sí, amb contrasenya llarga |
| **WPA3** | Sí, recomanat |

- **Personal**: una clau per a tothom.
- **Enterprise**: cada persona amb el seu usuari, contra un servidor RADIUS.
- WPS amb PIN: desactivat.
- Amagar el nom o filtrar per MAC no protegeix.

### 2.2.3 Riscos potencials dels serveis en xarxa

Cada servei actiu és una porta. Cal saber **quins hi ha**, **per què** i **qui els manté**.

```bash title="Què escolta en aquest equip?"
sudo ss -tulpn          # Linux
```

```powershell title="Windows"
Get-NetTCPConnection -State Listen
```

| Risc | Exemple | Mesura |
| --- | --- | --- |
| Servei oblidat | Base de dades de proves | Inventari i retirada |
| Sense xifrar | Telnet, FTP, HTTP | SSH, SFTP, HTTPS |
| Exposat sense necessitat | Escriptori remot a Internet | VPN |
| Credencials per defecte | Impressora, càmera | Canviar-les |
| Obsolet | SMBv1 | Desactivar-lo |

L'**inventari** es fa des de dins (què escolta) i des de fora (què es veu). Si no coincideixen, hi ha alguna cosa per investigar.

### 2.2.4 Intents de penetració

Un **test d'intrusió** és un atac autoritzat per trobar debilitats abans que un altre. Els intents reals es veuen així:

| Senyal | Pot ser |
| --- | --- |
| Moltes connexions a ports diferents | Escaneig |
| Molts errors de contrasenya en un compte | Força bruta |
| Un error en molts comptes | Ruixat de contrasenyes |
| Accés correcte a les 3 de la matinada | Credencial robada |
| Connexions periòdiques a la mateixa adreça | Programari maliciós que espera ordres |

Mesures: bloqueig temporal després d'uns quants errors, MFA, alertes, segmentació i un pla de resposta.

!!! danger "Escanejar sense permís"
    Fer servir un escàner contra equips que no són teus pot ser delicte. A l'aula només es fa dins del laboratori.

## Complements

### Falsos positius i falsos negatius

| | Hi ha atac | No n'hi ha |
| --- | --- | --- |
| **Avisa** | Encert | **Fals positiu** |
| **No avisa** | **Fals negatiu** | Correcte |

Massa falsos positius fan que ningú miri les alertes, i aleshores és com no tenir res.

### Aplicar més d'una capa

Un correu maliciós hauria de topar amb: filtre de correu → persona formada → antivirus → compte sense privilegis → tallafoc → còpia de seguretat. Cap capa és perfecta; totes juntes ho fan difícil.

## Preguntes de repàs

??? question "Quina diferència hi ha entre un virus i un cuc?"
    El virus necessita un fitxer i que algú l'executi; el cuc es propaga sol per la xarxa.

??? question "Un equip està infectat. Què és el primer que fas?"
    Desconnectar-lo de la xarxa, sense apagar-lo, i avisar.

??? question "Per què has de canviar les contrasenyes des d'un altre equip?"
    Perquè l'infectat podria registrar les noves.

??? question "El resum SHA-256 coincideix amb el del web. Tens garantia que el programa és autèntic?"
    Només que no s'ha fet malbé. Si han compromès el web, podrien haver canviat tots dos. La signatura digital és més fiable.

??? question "IDS o IPS: quin pot deixar sense servei per error?"
    L'IPS, perquè bloqueja. Un fals positiu talla trànsit legítim.

??? question "Un sol intent fallit en 200 comptes diferents. Què és?"
    Un ruixat de contrasenyes: una contrasenya comuna provada en molts comptes per evitar el bloqueig.

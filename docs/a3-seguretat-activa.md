# A3 · Programari maliciós, serveis i detecció

> **RA2.** Implanta mecanismes de seguretat activa, seleccionant i executant contramesures davant d'amenaces o
> atacs al sistema.
>
> **RA1** (criteri 1i). Identifica les fases de l'anàlisi forense davant d'atacs a un sistema.

!!! abstract "A3 · Programari maliciós, serveis i detecció (8 h, setmanes 8–11)"
    - **Pt3** Anàlisi d'una mostra inofensiva en una sandbox, comparació d'eines antimalware, comprovació
      d'actualitzacions, inventari de serveis amb Nmap dins del laboratori i un HIDS (Wazuh) que detecta canvis.
    - **Q3** Qüestionari de seguretat activa.
    - **Pe1** Prova individual del RA1 i el RA2 (setmana 11).

!!! danger "Abans de començar"
    Compromís ètic signat. Les mostres només s'obren a la MV `sandbox` (sense xarxa, amb instantània) i Nmap
    només s'apunta a màquines del teu laboratori.

## 1. Tipus d'amenaces lògiques

| Tipus | Què fa |
| --- | --- |
| Virus | S'enganxa a un fitxer i s'executa quan l'obres |
| Cuc | Es propaga sol per la xarxa aprofitant vulnerabilitats |
| Troià | Sembla un programa legítim i obre una porta a l'atacant |
| **Ransomware** | Xifra les dades i demana un rescat; sovint abans les roba (doble extorsió) |
| *Infostealer* | Roba contrasenyes, galetes de sessió i carteres del navegador |
| Rootkit | S'amaga en el sistema per mantenir l'accés |
| Botnet | Converteix l'equip en un soldat d'una xarxa controlada per l'atacant (DDoS, correu brossa) |
| Criptominer | Fa servir els recursos de l'equip per minar criptomonedes |

Altres atacs: força bruta i contrasenyes filtrades, home al mig (MITM), denegació de servei (DoS/DDoS) i atacs
a la **cadena de subministrament** (un programa o una actualització legítims manipulats).

## 2. Anatomia d'un atac: MITRE ATT&CK

[MITRE ATT&CK](https://attack.mitre.org/) és una base de coneixement (en anglès) de les **tàctiques** (l'objectiu
de cada fase) i **tècniques** (com s'aconsegueix) que fan servir els atacants reals.

| Tàctica | Exemple en un atac de ransomware a una pime |
| --- | --- |
| Accés inicial | Correu de pesca amb un adjunt (T1566) |
| Execució | Macro que llança PowerShell |
| Persistència | Tasca programada |
| Escalada de privilegis | Contrasenya d'administrador reutilitzada |
| Moviment lateral | RDP cap al servidor de fitxers |
| Exfiltració | Còpia de les dades a un núvol extern |
| Impacte | Xifratge de les dades i esborrat de les còpies (T1486, T1490) |

Cada tècnica té a la fitxa les **mitigacions** i com **detectar-la**. Les mesures **preventives** eviten l'atac
(actualitzar, MFA, formació); les **pal·liatives** en redueixen l'efecte (còpies, aïllament, desinfecció).

## 3. Anàlisi en entorn controlat

```text
1. Instantània de la MV sandbox (sense adaptador de xarxa).
2. Copia la mostra (a 1r: el fitxer de prova EICAR i mostres inofensives).
3. Observa: processos (Process Explorer / ps), fitxers creats, claus de registre, connexions intentades.
4. Passa-hi l'antimalware i anota què detecta i com l'anomena.
5. Torna a la instantània.
```

El fitxer **EICAR** és una cadena de text que tots els antimalware detecten com a «virus de prova»: serveix per
comprovar que l'eina funciona sense cap risc.

## 4. Eines preventives i pal·liatives

| Eina | Sistema | Ús |
| --- | --- | --- |
| Microsoft Defender | Windows | Antimalware integrat, protecció en temps real, protecció contra ransomware (accés controlat a carpetes) |
| ClamAV | Linux | Antimalware lliure, sobretot per a servidors de fitxers i correu |
| Malwarebytes, utilitats de desinfecció | Windows | Segona opinió i neteja |
| Servei antiransomware d'INCIBE | — | Ajuda per identificar el ransomware i saber si hi ha desxifrador |

```bash
$ sudo apt install clamav && sudo freshclam
$ clamscan -r --infected /home/usuari/Baixades
```

```powershell
PS> Update-MpSignature
PS> Start-MpScan -ScanType QuickScan
PS> Get-MpThreatDetection
```

## 5. Origen i actualització del programari

- **Origen**: instal·la des de repositoris oficials (apt, dnf, winget, Microsoft Store) o des del web del
  fabricant, i comprova la signatura (A2).
- **Signatura de codi a Windows**: `Get-AuthenticodeSignature .\instal·lador.exe` ha de dir `Valid`.
- **Actualitzacions de Windows**: Microsoft publica els pegats el segon dimarts de cada mes (*Patch Tuesday*); la
  [guia d'actualitzacions de seguretat (MSRC)](https://msrc.microsoft.com/update-guide) els detalla per CVE.

```bash
$ sudo apt update && apt list --upgradable
$ sudo apt install unattended-upgrades          # actualitzacions de seguretat automàtiques
$ sudo dnf check-update --security              # AlmaLinux
```

```powershell
PS> Get-HotFix | Sort-Object InstalledOn -Descending | Select-Object -First 5
```

## 6. Inventari i control dels serveis de xarxa

Cada servei escoltant en un port és una porta d'entrada. Primer s'inventaria, després es tanca el que no cal.

```bash
$ sudo ss -tulpn                                # què escolta en aquesta màquina i quin procés
$ nmap -sV 192.168.10.10                        # des d'una altra màquina del laboratori
$ nmap -sV -p- --open 172.16.0.0/24             # tots els ports de la DMZ del teu laboratori
```

Per trobar vulnerabilitats conegudes dels serveis: **Greenbone/OpenVAS Community** (escàner de vulnerabilitats)
i **Lynis** (auditoria local d'un Linux).

!!! warning "Nmap és legal, l'ús que en fas pot no ser-ho"
    Escanejar sistemes sense autorització pot ser un delicte i sempre és una falta del compromís ètic.

## 7. Xarxes sense fils

| Protocol | Estat |
| --- | --- |
| WEP | Trencat en minuts. Prohibit |
| WPA2-Personal (PSK) | Acceptable amb una clau llarga; vulnerable a atacs de diccionari sobre la captura de l'encaixada i a KRACK sense pegats |
| WPS | Desactiva'l: el PIN es pot endevinar |
| **WPA3-Personal (SAE)** | Recomanat: resisteix els atacs de diccionari fora de línia |
| WPA2/WPA3-Enterprise | Cada usuari amb les seves credencials contra un servidor RADIUS (802.1X). A C037 |

## 8. Sistemes de detecció d'intrusions

| | Detecten… | Exemples |
| --- | --- | --- |
| **NIDS** (de xarxa) | Patrons d'atac en el trànsit d'un segment | Suricata, Snort 3, Zeek |
| **HIDS** (de host) | Canvis de fitxers, inicis de sessió, processos d'un equip | Wazuh, OSSEC |
| Per **signatures** | Atacs coneguts | Regles de Suricata |
| Per **anomalies** | Comportament fora del normal | Línia de base de trànsit |

Un **IDS** avisa; un **IPS** a més bloqueja. Suricata pot fer de tots dos a OPNsense; a C037 el posaràs en
producció.

```text
# Agent Wazuh: vigilància d'integritat de fitxers (ossec.conf de l'agent)
<syscheck>
  <directories check_all="yes" realtime="yes">/etc,/var/www</directories>
</syscheck>
```

## 9. Fases de l'anàlisi forense

| Fase | Què es fa |
| --- | --- |
| Identificació | Detectar l'incident i delimitar quins sistemes hi estan implicats |
| Preservació | Aïllar el sistema sense apagar-lo si cal la memòria; **cadena de custòdia** |
| Adquisició | Copiar les evidències per **ordre de volatilitat** (RFC 3227): memòria, connexions, processos, disc; calcular-ne el resum |
| Anàlisi | Treballar sempre sobre còpies: línia de temps, registres, fitxers |
| Informe | Què ha passat, com, abast i recomanacions, comprensible per a la direcció |

A C038 (2n) faràs una anàlisi forense completa.

## 10. Comprovació

**Pt3:** fitxa MITRE ATT&CK d'una tècnica amb resum en anglès; observació d'EICAR a la sandbox amb Defender i
ClamAV; signatura d'un instal·lador i estat d'actualització de les MV; inventari amb `ss` i Nmap dels serveis
del laboratori (abans i després de tancar-ne un); agent Wazuh que genera una alerta en modificar un fitxer de
`/etc`; esquema de les fases forenses aplicat al cas.

## Autoavaluació

??? question "Per què el ransomware actual esborra les còpies de seguretat?"
    Perquè sense còpies la víctima té més incentius per pagar; per això cal una còpia fora de línia o immutable.

??? question "Quina diferència hi ha entre un IDS i un IPS?"
    L'IDS detecta i avisa; l'IPS a més bloqueja el trànsit maliciós.

??? question "Per què l'adquisició d'evidències segueix l'ordre de volatilitat?"
    Perquè la memòria i les connexions es perden en apagar l'equip, mentre que el disc es conserva.

??? question "Per què WPA3-Personal és millor que WPA2-Personal?"
    Perquè l'intercanvi SAE impedeix provar contrasenyes fora de línia a partir d'una captura de l'encaixada.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 2a Classifica els principals tipus d'amenaces lògiques contra un sistema informàtic. | 1 |
| 2b Verifica l'origen i l'autenticitat de les aplicacions en un equip, així com l'estat d'actualització del sistema operatiu. | 5 |
| 2c* Identifica l'anatomia dels atacs més habituals i les mesures preventives i pal·liatives, amb el marc MITRE ATT&CK. | 2 |
| 2d Analitza diversos tipus d'amenaces, atacs i programari maliciós, en entorns d'execució controlats. | 3 |
| 2e Implanta aplicacions específiques per a la detecció d'amenaces i l'eliminació de programari maliciós. | 4, 8 |
| 2g* Avalua les mesures de seguretat dels protocols usats en xarxes sense fils (WEP, WPA2, WPA3). | 7 |
| 2h Reconeix la necessitat d'inventariar i controlar els serveis de xarxa que s'executen en un sistema. | 6 |
| 2i Descriu els tipus i característiques dels sistemes de detecció d'intrusions. | 8 |
| 2j* Interpreta documentació professional en llengua anglesa. | 2 |
| 1i Identifica les fases de l'anàlisi forense davant d'atacs a un sistema. | 9 |

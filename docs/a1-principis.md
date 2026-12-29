# A1 · Principis, vulnerabilitats, persones i contrasenyes

> **RA1.** Adopta pautes i pràctiques de tractament segur de la informació, reconeixent les vulnerabilitats
> d'un sistema informàtic i la necessitat d'assegurar-lo.

!!! abstract "A1 · Principis, vulnerabilitats, persones i contrasenyes (6 h, setmanes 1–3)"
    - **Pt1** Anàlisi de riscos de `empresa.lab`, classificació de vulnerabilitats reals amb CVE i CVSS i
      política de contrasenyes amb gestor de contrasenyes i MFA.
    - **Q1** Qüestionari de principis, enginyeria social i contrasenyes.

!!! example "El cas"
    `empresa.lab` té 15 treballadors, un servidor de fitxers i una web. El mes passat un treballador va entrar
    les seves credencials en una pàgina falsa que imitava el correu de l'empresa. La direcció vol saber què ha
    de protegir primer i quines normes de contrasenyes ha de posar.

## 1. Què protegim: la tríada CIA

| Principi | Què vol dir | Exemple d'atac | Exemple de mesura |
| --- | --- | --- | --- |
| **Confidencialitat** | Només hi accedeix qui està autoritzat | Robatori d'un portàtil sense xifrar | Xifratge de disc, control d'accés |
| **Integritat** | La informació no s'altera sense que es noti | Modificació d'una factura | Resums (*hash*), signatura digital |
| **Disponibilitat** | El servei funciona quan cal | Ransomware, caiguda del servidor | Còpies, redundància (A7) |

S'hi afegeixen l'**autenticitat** (qui diu ser-ho, ho és) i la **traçabilitat** o no repudi (queda registre de
qui ha fet què). La **fiabilitat** és la probabilitat que el sistema faci el que ha de fer.

## 2. Seguretat física i lògica

| Seguretat física | Seguretat lògica |
| --- | --- |
| Protegeix el maquinari i l'entorn: control d'accés a la sala, SAI, detecció d'incendis, temperatura | Protegeix programari i dades: comptes, permisos, xifratge, tallafocs, antimalware, còpies |
| Amenaces: robatori, incendi, inundació, tall de corrent | Amenaces: programari maliciós, accés no autoritzat, errors humans |

Una mesura lògica no serveix de res si algú pot emportar-se el disc (per això es xifra), i una sala tancada no
serveix si la contrasenya de l'administrador és `admin`.

## 3. Vulnerabilitats, amenaces i risc

- **Vulnerabilitat**: debilitat d'un sistema (un error de programari, una configuració per defecte, una persona
  sense formació).
- **Amenaça**: qui o què pot aprofitar-la (un atacant, un incendi, un error).
- **Risc** = probabilitat que l'amenaça aprofiti la vulnerabilitat × impacte.

| Identificador | Què és | On es consulta |
| --- | --- | --- |
| **CVE** | Codi únic d'una vulnerabilitat publicada (`CVE-2026-xxxxx`) | [cve.org](https://www.cve.org/), [NVD](https://nvd.nist.gov/) |
| **CVSS** | Puntuació de gravetat de 0 a 10 (versió 4.0) | Fitxa de la vulnerabilitat a NVD |
| **CWE** | Tipus d'error que la causa (p. ex. CWE-79, XSS) | [cwe.mitre.org](https://cwe.mitre.org/) |
| **KEV** | Catàleg de vulnerabilitats que s'estan explotant | [CISA KEV](https://www.cisa.gov/known-exploited-vulnerabilities-catalog) |
| **EUVD** | Base de dades europea de vulnerabilitats d'ENISA | [euvd.enisa.europa.eu](https://euvd.enisa.europa.eu/) |

Els avisos en castellà i en català: [INCIBE-CERT](https://www.incibe.es/incibe-cert/alerta-temprana/avisos),
[CCN-CERT](https://www.ccn-cert.cni.es/) i l'[Agència de Ciberseguretat de Catalunya](https://ciberseguretat.gencat.cat/ca/inici).

| CVSS | Gravetat | Què fer a `empresa.lab` |
| --- | --- | --- |
| 9,0–10 | Crítica | Actualitzar o mitigar el mateix dia |
| 7,0–8,9 | Alta | Aquesta setmana |
| 4,0–6,9 | Mitjana | Al pròxim cicle d'actualitzacions |
| 0,1–3,9 | Baixa | Valorar |

Si una vulnerabilitat és al catàleg KEV, es tracta com a crítica encara que el CVSS sigui més baix.

## 4. Enginyeria social

L'enginyeria social ataca les persones, no les màquines. És l'origen de la majoria d'incidents a les pimes.

| Tècnica | Com funciona |
| --- | --- |
| **Pesca** (*phishing*) | Correu massiu que imita un servei conegut i porta a una pàgina falsa |
| **Pesca dirigida** (*spear phishing*) | Correu personalitzat amb dades reals de la víctima (càrrec, companys) |
| **SMS i trucades** (*smishing*, *vishing*) | Missatges de «paquet retingut», trucades del «servei tècnic» |
| **Suplantació amb IA** | Veu o vídeo sintètics que imiten un directiu per demanar una transferència |
| **Pretext i esquer** | Una història creïble, o un llapis USB «oblidat» al pàrquing |

Com reconèixer un correu de pesca: remitent real (no el nom que es mostra), enllaç que no coincideix amb el text
(passa el ratolí per sobre sense fer clic), urgència, amenaça o premi, adjunts inesperats.

!!! tip "La teva exposició"
    El que publiques a les xarxes (on treballes, qui són els teus companys, quan fas vacances) és la matèria
    primera de la pesca dirigida. A C038 estudiaràs l'OSINT a fons.

!!! tip "Per aprofundir: phishing i fals directiu"
    Material opcional de Correu segur: el [phishing d'avui](https://diegogonzalez48.github.io/Correu-Segur/l6-phishing/), el [frau del fals directiu](https://diegogonzalez48.github.io/Correu-Segur/l7-frau/) i un [triatge en grup](https://diegogonzalez48.github.io/Correu-Segur/labs/lab3/) que no necessita ordinador.

## 5. Contrasenyes, MFA i claus d'accés

Les recomanacions actuals (NIST SP 800-63B-4 i guies CCN-STIC) han canviat respecte a les de fa uns anys:

| Abans | Ara |
| --- | --- |
| 8 caràcters amb majúscules, números i símbols | **Longitud**: mínim 15 caràcters si és l'únic factor (8 amb MFA); s'admeten frases de pas |
| Canviar-la cada 90 dies | **Sense caducitat forçada**; només es canvia si hi ha indicis de compromís |
| Preguntes de seguretat | Prohibides |
| Qualsevol contrasenya que compleixi les regles | Es comprova contra **llistes de contrasenyes filtrades** |

- **Gestor de contrasenyes** (KeePassXC, Bitwarden): una contrasenya diferent i aleatòria per a cada servei.
- **Autenticació multifactor (MFA)**: alguna cosa que saps (contrasenya), que tens (mòbil, clau de seguretat) o
  que ets (biometria). El codi TOTP d'una app és molt millor que un SMS.
- **Claus d'accés** (*passkeys*, FIDO2/WebAuthn): substitueixen la contrasenya per una clau criptogràfica lligada
  al dispositiu i al lloc web; no es poden «pescar» en una pàgina falsa.

```bash
# Política de contrasenyes local a Ubuntu (pam_pwquality)
$ sudo apt install libpam-pwquality
$ sudo nano /etc/security/pwquality.conf
minlen = 15
dictcheck = 1
usercheck = 1
```

```powershell
PS> net accounts /minpwlen:15 /maxpwage:unlimited /lockoutthreshold:10
```

## 6. Biometria

| Avantatges | Inconvenients |
| --- | --- |
| No s'oblida ni es presta | No es pot canviar si es filtra |
| Ràpida i còmoda | Errors: **FAR** (accepta qui no és) i **FRR** (rebutja qui sí que és) |
| Bona com a segon factor | És una dada personal especialment protegida (RGPD, art. 9) |

La biometria del mòbil o del portàtil (Windows Hello) desbloqueja una clau guardada al xip del dispositiu; la
dada biomètrica no surt de l'equip.

## 7. Comprovació

**Pt1:** taula d'actius de `empresa.lab` amb el risc de cadascun (probabilitat × impacte), tres vulnerabilitats
reals de programari de l'empresa amb el CVE, el CVSS i si són al KEV, anàlisi de dos correus de pesca, política
de contrasenyes justificada amb NIST SP 800-63B-4, gestor de contrasenyes configurat i un compte de prova amb
MFA TOTP (captures sense secrets).

## Autoavaluació

??? question "Una contrasenya de 8 caràcters amb símbols que caduca cada mes, és una bona política?"
    No. Ara es prioritza la longitud, no forçar canvis periòdics (porten a contrasenyes previsibles) i
    comprovar-les contra llistes de contrasenyes filtrades, amb MFA sempre que es pugui.

??? question "Per què una clau d'accés (passkey) protegeix contra la pesca?"
    Perquè va lligada al domini real del lloc web: en una pàgina falsa, el navegador no la fa servir.

??? question "Quina diferència hi ha entre vulnerabilitat, amenaça i risc?"
    La vulnerabilitat és la debilitat, l'amenaça és qui o què la pot aprofitar i el risc combina la
    probabilitat que passi i l'impacte que tindria.

??? question "Per què la biometria es considera una dada especialment protegida?"
    Perquè identifica de manera única una persona i no es pot canviar si es filtra.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 1a Valora la importància d'assegurar la privadesa, coherència i disponibilitat de la informació en els sistemes informàtics. | 1 |
| 1b Descriu les diferències entre seguretat física i lògica. | 2 |
| 1c* Classifica les principals vulnerabilitats d'un sistema informàtic, segons la tipologia i origen, amb els identificadors CVE i la puntuació CVSS. | 3 |
| 1d* Contrasta la incidència de les tècniques d'enginyeria social en els fraus informàtics. | 4 |
| 1e* Adopta polítiques de contrasenyes d'acord amb les recomanacions actuals i l'autenticació multifactor. | 5 |
| 1f* Valora els avantatges que suposa la utilització de sistemes biomètrics i de claus d'accés. | 5, 6 |

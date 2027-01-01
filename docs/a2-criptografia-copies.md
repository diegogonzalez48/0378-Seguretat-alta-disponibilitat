# A2 · Criptografia, signatura i còpies de seguretat

> **RA1.** Adopta pautes i pràctiques de tractament segur de la informació, reconeixent les vulnerabilitats
> d'un sistema informàtic i la necessitat d'assegurar-lo.
>
> **RA2** (criteri 2f). Implanta mecanismes de seguretat activa, seleccionant i executant contramesures davant
> d'amenaces o atacs al sistema.

!!! abstract "A2 · Criptografia, signatura i còpies de seguretat (8 h, setmanes 4–7)"
    - **Pt2** Integritat de descàrregues, xifratge i signatura amb GnuPG i Thunderbird, xifratge de disc i pla
      de còpies 3-2-1 amb una restauració provada.
    - **Q2** Qüestionari de criptografia i còpies.

!!! example "El cas"
    `empresa.lab` envia pressupostos confidencials per correu i guarda les factures en un únic disc del
    servidor. Vol que ningú pugui llegir ni alterar els documents pel camí, i no perdre res si un ransomware
    xifra el servidor.

## 1. Resums (hash) i integritat

Una **funció de resum** transforma qualsevol fitxer en un valor de mida fixa. Si canvia un sol bit, el resum
canvia del tot, i no es pot recuperar el fitxer a partir del resum.

| Algorisme | Mida | Estat |
| --- | --- | --- |
| MD5 | 128 bits | **Trencat**: es poden fabricar col·lisions. Només per detectar errors de còpia |
| SHA-1 | 160 bits | **Trencat** (col·lisió pràctica des del 2017) |
| SHA-256 / SHA-512 | 256 / 512 bits | Segur, el més habitual |
| SHA-3 | variable | Segur, disseny diferent |

```bash
$ sha256sum ubuntu-26.04-live-server-amd64.iso
$ sha256sum -c SHA256SUMS --ignore-missing      # compara amb la llista oficial
```

```powershell
PS> Get-FileHash .\fitxer.iso -Algorithm SHA256
```

Comprovar el resum només serveix si la llista de resums és autèntica: per això es **signa** (apartat 3).

!!! note "Contrasenyes"
    Les contrasenyes no es guarden amb SHA-256 sol, sinó amb funcions lentes i amb sal: **Argon2**, **bcrypt**
    o **yescrypt** (el que fa servir Ubuntu a `/etc/shadow`).

## 2. Xifratge simètric i asimètric

| | Simètric | Asimètric |
| --- | --- | --- |
| Claus | Una de sola, compartida | Parell: **pública** (es reparteix) i **privada** (no surt mai de l'equip) |
| Velocitat | Molt ràpid | Lent |
| Problema | Com fer arribar la clau a l'altre | Com saber que la clau pública és de qui diu ser |
| Algorismes | AES-256, ChaCha20 | RSA (≥ 3072 bits), corbes el·líptiques (Ed25519, X25519) |

A la pràctica es fa servir **xifratge híbrid**: l'asimètric protegeix una clau simètrica aleatòria, i la clau
simètrica xifra les dades. Així funcionen TLS, GnuPG i les VPN.

| Vull… | Xifro amb… | Desxifro amb… |
| --- | --- | --- |
| Que només el destinatari ho llegeixi | La clau **pública** del destinatari | La seva clau privada |
| Demostrar que ho he escrit jo (signar) | La meva clau **privada** (sobre el resum) | Qualsevol, amb la meva clau pública |

!!! info "Criptografia postquàntica"
    Un ordinador quàntic prou gran trencaria RSA i les corbes el·líptiques. El NIST va publicar el 2024 els
    estàndards **ML-KEM** (intercanvi de claus) i **ML-DSA** (signatura). OpenSSH ja fa servir per defecte un
    intercanvi híbrid amb ML-KEM. Les dades que han de ser secretes molts anys ja s'han de protegir així.

## 3. GnuPG

```bash
$ gpg --full-generate-key                    # tipus ECC (Ed25519/Cv25519), caducitat 2 anys
$ gpg --list-keys --keyid-format long
$ gpg --armor --export ana@empresa.lab > ana.asc       # clau pública per compartir
$ gpg --import pau.asc
$ gpg --fingerprint pau@empresa.lab           # comprova l'empremta per un altre canal!
$ gpg --encrypt --sign -r pau@empresa.lab pressupost.pdf
$ gpg --decrypt pressupost.pdf.gpg > pressupost.pdf
$ gpg --verify SHA256SUMS.gpg SHA256SUMS      # verificar una descàrrega signada
$ gpg --gen-revoke ana@empresa.lab > revocacio.asc     # guarda-la fora de l'equip
```

La confiança es basa a comprovar l'**empremta** de la clau en persona o per telèfon. Sense aquest pas, un
atacant podria fer-te arribar una clau pública falsa.

**Correu**: Thunderbird porta OpenPGP integrat (Configuració del compte → Xifratge d'extrem a extrem). Pots
signar, xifrar o les dues coses en cada missatge.

## 4. Certificats i PKI

Un **certificat X.509** és una clau pública signada per una **autoritat de certificació** (CA) que dona fe de qui
n'és el titular. Els navegadors confien en una llista de CA arrel.

```bash
$ openssl s_client -connect www.boe.es:443 -servername www.boe.es </dev/null 2>/dev/null \
    | openssl x509 -noout -subject -issuer -dates
```

| Certificat | Ús |
| --- | --- |
| TLS de servidor | HTTPS, correu, VPN |
| Personal (idCAT, DNIe, FNMT) | Signar documents i identificar-se davant l'Administració |
| De signatura de codi | Comprovar l'origen d'un programa (A3) |

A C037 (2n) muntaràs una CA interna per a tots els serveis de `empresa.lab`.

## 5. Xifratge de disc

| Eina | Sistema | Notes |
| --- | --- | --- |
| **BitLocker** | Windows Pro/Enterprise | Fa servir el TPM; guarda la **clau de recuperació** fora de l'equip |
| **LUKS** | Linux | Opció «xifrar el disc» de l'instal·lador d'Ubuntu |
| **VeraCrypt** | Multiplataforma | Contenidors i unitats USB |

```bash
# Contenidor LUKS en un llapis USB (esborra el contingut!)
# cryptsetup luksFormat /dev/sdb1
# cryptsetup open /dev/sdb1 usbxifrat
# mkfs.ext4 /dev/mapper/usbxifrat
```

Xifrar el disc protegeix les dades **si roben l'equip apagat**. Amb l'equip encès i la sessió oberta, no protegeix.

## 6. Còpies de seguretat

[![Tres còpies en dos suports, una fora i immutable: el programa de segrest xifra les dues connectades però no la de fora](assets/images/copies-321.svg){ width="800" loading=lazy }](assets/images/copies-321.svg)

| Tipus | Copia | Restaurar necessita |
| --- | --- | --- |
| Completa | Tot | Només la darrera completa |
| Incremental | El que ha canviat des de la darrera còpia (de qualsevol tipus) | La completa + totes les incrementals |
| Diferencial | El que ha canviat des de la darrera completa | La completa + la darrera diferencial |

**Regla 3-2-1-1-0**: **3** còpies, en **2** suports diferents, **1** fora de l'empresa, **1** fora de línia o
immutable (que el ransomware no pugui esborrar) i **0** errors en les proves de restauració.

```bash
$ restic -r /mnt/discusb/repo init
$ restic -r /mnt/discusb/repo backup /srv/factures
$ restic -r /mnt/discusb/repo snapshots
$ restic -r /mnt/discusb/repo restore latest --target /tmp/prova-restauracio
$ restic -r /mnt/discusb/repo forget --keep-daily 7 --keep-weekly 4 --prune
```

restic xifra i deduplica les còpies. A Windows, Veeam Agent Free o la còpia de seguretat de Windows fan la funció
equivalent. **Una còpia que no s'ha restaurat mai no és una còpia, és una esperança.**

!!! tip "Per aprofundir: Còpies segures"
    L'última ordre neteja **per quantitat** i serveix per a un disc que només toca l'administrador. Si un intrús pot afegir còpies falses, aquesta neteja pot acabar esborrant les bones: ho veuràs al
    [lab 2 de Còpies segures](https://diegogonzalez48.github.io/Copies-Segures/labs/lab2-intrus/). Si comences, llegeix abans la [teoria](https://diegogonzalez48.github.io/Copies-Segures/teoria/), que no demana instal·lar res.

## 7. Comprovació

**Pt2:** verificació del resum i de la signatura d'una ISO, parell de claus GnuPG amb l'empremta comprovada amb
un company, un correu signat i xifrat amb Thunderbird, un certificat TLS inspeccionat amb OpenSSL, un volum
xifrat (BitLocker, LUKS o VeraCrypt) i un pla de còpies 3-2-1 amb restic programat i una restauració real a una
altra carpeta, comparant els resums dels fitxers originals i restaurats.

## Autoavaluació

??? question "Amb quina clau xifres un fitxer perquè només el pugui llegir la Marta?"
    Amb la clau pública de la Marta; només la seva clau privada el pot desxifrar.

??? question "Per què cal comprovar l'empremta d'una clau pública per un altre canal?"
    Perquè un atacant podria fer-te arribar una clau falsa amb el nom de la Marta; l'empremta comprovada en
    persona o per telèfon ho evita.

??? question "Quina diferència hi ha entre una còpia incremental i una diferencial?"
    La incremental copia el que ha canviat des de la darrera còpia; la diferencial, des de la darrera completa.

??? question "Què protegeix el xifratge de disc i què no?"
    Protegeix les dades si roben l'equip apagat; no protegeix si l'equip és encès amb la sessió oberta.

## Criteris d'avaluació treballats

| Criteri | Apartat |
| --- | --- |
| 1g Aplica tècniques criptogràfiques en l'emmagatzematge i la transmissió de la informació. | 1–5 |
| 1j* Planifica còpies de seguretat seguint la regla 3-2-1 i comprova que es poden restaurar. | 6 |
| 2f Utilitza tècniques de xifratge, signatures i certificats digitals en un entorn de treball basat en l'ús de xarxes públiques. | 3, 4 |

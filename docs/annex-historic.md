# Annex · De l'antic MP11 a 2026-27

L'antic MP11 Seguretat i alta disponibilitat (99 h, a 2n, organitzat per unitats formatives) es va extingir el
curs 2025-26. Al perfil de ciberseguretat el mòdul passa a 1r amb 55 h al centre i 33 h d'estada a l'empresa, i
s'organitza per resultats d'aprenentatge. Aquesta taula indica on ha anat cada bloc i què canvia.

| Bloc de l'antic MP11 | On és ara | Què canvia |
| --- | --- | --- |
| Seguretat física i lògica, contrasenyes, criptografia, còpies | [A1](a1-principis.md), [A2](a2-criptografia-copies.md) | MFA, claus d'accés, NIST SP 800-63B-4, criptografia postquàntica, còpies immutables (3-2-1-1-0) |
| Legislació (LOPD, LSSI) | [A8](a8-legislacio.md) | RGPD i LOPDGDD; s'hi afegeixen l'ENS, NIS2, la ISO/IEC 27001:2022 i el Reglament de ciberresiliència |
| Seguretat activa: antivirus, actualitzacions, Wi-Fi, IDS | [A3](a3-seguretat-activa.md) | MITRE ATT&CK, sandbox, inventari amb Nmap, Wazuh com a HIDS, WPA3 |
| Accés remot: VPN, servidor d'autenticació | [A4](a4-perimetre-vpn.md) | WireGuard com a VPN principal, MFA a la passarel·la, introducció d'adreçament (0370 és de 2n) |
| Tallafocs i servidors intermediaris | [A5](a5-tallafocs.md), [A6](a6-proxy.md) | nftables en lloc d'iptables, OPNsense, Squid 7, proxy invers amb Nginx o HAProxy |
| Alta disponibilitat i virtualització | [A7](a7-alta-disponibilitat.md) | keepalived, HAProxy 3.4 LTS i clúster Proxmox VE amb HA |

## Recursos antics que es revisen

| Recurs | Situació | Alternativa |
| --- | --- | --- |
| eCryptfs (xifratge de carpetes a Linux) | Sense manteniment actiu | LUKS, VeraCrypt |
| Còpies amb Windows Server Essentials | Producte retirat | Veeam Agent Free, còpia de seguretat de Windows, restic |
| `iptables` | Substituït per nftables a les distribucions actuals | nftables, ufw, firewalld |
| Geolocalització de publicacions a xarxes socials | OSINT: es tracta a fons a C038 | Exposició pròpia a l'[A1](a1-principis.md) |
| Antic AZ-500 com a certificació de referència | Retirat el 31/8/2026 | SC-900 (fonaments), SC-500 |

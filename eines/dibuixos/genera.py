"""Genera els dibuixos del web.

    python3 eines/dibuixos/genera.py    ->  docs/assets/images/*.svg

Els SVG es desen al repositori: el web no carrega cap script ni cap CDN.
Per canviar un dibuix, edita aquest fitxer i torna'l a executar; no retoquis
els SVG a mà. L'estil (estil.py) és el mateix a tots els mòduls.
"""
from estil import *


def claus():
    d = Dibuix("claus-publica-privada", 480, "Xifrar i signar fan servir claus diferents",
        "Per xifrar un document per a la Carla s'usa la clau pública de la Carla i només la seva privada l'obre. Per signar, la Berta usa la seva clau privada i tothom ho comprova amb la pública de la Berta.")
    for y, c, t, a, b, k1, k2, peu in (
        (62, "b", "Xifrar: que només ho llegeixi la Carla", "La Berta escriu", "La Carla llegeix", ("pública de la", "Carla"), ("privada de la", "Carla"), "Qualsevol la pot tancar. Només la Carla la pot obrir."),
        (240, "o", "Signar: que se sàpiga que és de la Berta", "La Berta signa", "Qualsevol comprova", ("privada de la", "Berta"), ("pública de la", "Berta"), "Només la Berta la pot fer. Qualsevol la pot comprovar.")):
        col = C[c][0]; d.zona(28, y, 744, 162, t, c)
        d.persona(92, y + 74, col); d.text(92, y + 114, a, 14, pes=600)
        d.persona(708, y + 74, col); d.text(700, y + 114, b, 14, pes=600)
        d.linia([(122, y + 74), (226, y + 74)], col, 3, fletxa=True); d.linia([(336, y + 74), (464, y + 74)], col, 3, fletxa=True); d.linia([(574, y + 74), (678, y + 74)], col, 3, fletxa=True)
        for x, k in ((281, k1), (519, k2)):
            d.caixa(x - 53, y + 38, 106, 76, FONS, col, 8); d.clau(x - 4, y + 54, col); d.text(x, y + 84, k[0], 13); d.text(x, y + 102, k[1], 14, col, pes=700)
        d.text(400, y + 62, "viatja", 13, SUAU); d.text(400, y + 146, peu, 14, pes=600)
    d.nota(418, "La clau privada no surt mai de casa. Comprova l'empremta d'una clau pública per un altre canal.")
    return d


def copies():
    d = Dibuix("copies-321", 400, "La regla 3-2-1, i què passa si entra un programa de segrest",
        "Tres còpies de les dades: l'original, una en un altre suport i una fora de l'edifici que no es pot modificar. El programa de segrest xifra l'original i el disc connectat, però no la còpia immutable.")
    d.zona(28, 62, 480, 216, "A l'empresa", "b"); d.zona(532, 62, 240, 216, "Fora de l'edifici", "t")
    d.servidor(132, 150, BLAU); d.text(132, 196, "1 · Original", 15, pes=700); d.text(132, 216, "al servidor", 13, SUAU)
    d.disc(388, 150, 76, 58, "b"); d.text(388, 196, "2 · Còpia", 15, pes=700); d.text(388, 216, "disc connectat", 13, SUAU)
    d.disc(652, 150, 76, 58, "t"); d.text(652, 196, "3 · Còpia", 15, pes=700); d.text(652, 216, "immutable o desconnectada", 13, SUAU)
    d.linia([(168, 150), (342, 150)], BLAU, 3, fletxa=True); d.text(254, 138, "cada hora", 13, SUAU); d.linia([(434, 150), (606, 150)], TEAL, 3, fletxa=True); d.text(478, 138, "cada nit", 13, SUAU)
    d.creu(66, 250); d.text(86, 255, "xifrat pel segrest", 14, VERMELL, "start", 600); d.creu(322, 250); d.text(342, 255, "també: era connectat", 14, VERMELL, "start", 600); d.be(560, 250); d.text(580, 255, "es pot restaurar", 14, TEAL, "start", 600)
    d.nota(300, "3 còpies · 2 suports diferents · 1 fora. I una que ningú no pugui modificar durant un temps.", "Un RAID no compta com a còpia: el que s'esborra, s'esborra a tots els discos alhora.", "Una còpia que no s'ha restaurat mai no se sap si funciona.")
    return d


def zones():
    d = Dibuix("zones-perimetre", 506, "Tres zones i un tallafocs al mig",
        "El tallafocs fw01 separa internet, la xarxa interna i la DMZ. D'internet només s'arriba al web de la DMZ per HTTPS i a la VPN. La LAN surt a fora i administra la DMZ. La DMZ no pot començar connexions cap a la LAN.")
    d.nuvol(400, 96); d.text(398, 102, "Internet", 13, pes=600); d.text(452, 92, "client remot", 14, SUAU, "start"); d.text(452, 111, "i atacants", 14, SUAU, "start")
    d.zona(28, 290, 340, 140, "LAN · 192.168.10.0/24", "t"); d.zona(432, 290, 340, 140, "DMZ · 172.16.0.0/24", "o")
    d.mur(400, 216); d.etiqueta(400, 262, "fw01", VERMELL, FONS, 14)
    d.pc(96, 356, TEAL); d.text(96, 396, "pc01", 14, pes=700); d.servidor(256, 356, TEAL); d.text(256, 396, "srv01", 14, pes=700); d.text(256, 414, "RADIUS", 13, SUAU)
    d.servidor(520, 356, TARONJA); d.text(520, 396, "web01", 14, pes=700); d.servidor(680, 356, TARONJA); d.text(680, 396, "proxy01", 14, pes=700)
    d.linia([(400, 120), (400, 184)], TINTA, 3, doble=True)
    d.linia([(418, 212), (620, 212), (620, 284)], TEAL, 3, fletxa=True); d.etiqueta(620, 190, "443: només el web", TEAL, FONS, 14); d.be(740, 190)
    d.linia([(180, 284), (180, 212), (382, 212)], TEAL, 3, fletxa=True); d.etiqueta(180, 190, "navegar: 80 i 443", TEAL, FONS, 14); d.be(60, 190)
    d.linia([(428, 340), (376, 340)], VERMELL, 3, fletxa=True, ratlla="6 4"); d.creu(402, 372); d.text(402, 322, "no", 15, VERMELL, pes=700)
    d.nota(446, "La DMZ no pot començar connexions cap a la LAN. Si algú entra a web01, es queda a la DMZ.", )
    return d


def filtre():
    d = Dibuix("tallafocs-ordre", 470, "Què fa un tallafocs amb cada paquet",
        "El paquet passa per una llista de regles en ordre. Primer, si és d'una connexió ja acceptada, passa. Després es compara amb cada regla permesa. Si cap no coincideix, es registra i es descarta.")
    d.bloc(112, 104, 150, 54, "Paquet", "arriba", c="b"); d.linia([(112, 132), (112, 152)], TINTA, 2.6, fletxa=True)
    passos = (("1", "És d'una connexió que ja vaig acceptar?", "ct state established,related accept"), ("2", "Va al web públic?", "ip daddr 172.16.0.10 tcp dport 443 accept"), ("3", "És la LAN que surt a navegar?", 'iifname "lan0" tcp dport { 80, 443 } accept'))
    for i, (n, q, r) in enumerate(passos):
        y = 156 + i * 74
        d.caixa(40, y, 520, 58, FONS, TEAL, 9, 1.8); d.numero(66, y + 29, n); d.text(92, y + 25, q, 15, anc="start", pes=700); d.text(92, y + 46, r, 13, SUAU, "start", mono=True)
        d.linia([(562, y + 29), (664, y + 29)], TEAL, 3, fletxa=True); d.text(612, y + 20, "sí", 14, TEAL, pes=700)
        d.linia([(112, y + 60), (112, y + 72)], TINTA, 2.6, fletxa=True); d.text(126, y + 71, "no", 13, SUAU, "start")
    d.bloc(716, 259, 100, 206, "Passa", c="t", ple=True)
    d.caixa(40, 378, 520, 44, VERMELL_C, VERMELL, 9, 1.8); d.text(60, 405, "Cap regla no coincideix: es registra i es descarta", 15, VERMELL, "start", 700); d.linia([(562, 400), (664, 400)], VERMELL, 3, fletxa=True); d.bloc(716, 400, 100, 44, "Fora", c="v", ple=True)
    d.text(400, 450, "Mana la primera que coincideix. Una regla que va darrere d'una de més àmplia no s'aplica mai.", 14, pes=600)
    return d


def proxys():
    d = Dibuix("proxy-directe-invers", 436, "Dos proxys que miren cap a costats diferents",
        "El proxy directe és a la sortida i representa la gent de dins quan navega. El proxy invers és a l'entrada i representa els servidors web davant dels visitants.")
    for y, t, c, peu in ((62, "Proxy directe: surt en nom de la gent de dins", "b", "Identifica usuaris, filtra i desa còpies. Protegeix la gent."), (226, "Proxy invers: rep en nom dels servidors", "o", "Posa el TLS, reparteix i amaga els de dins. Protegeix els servidors.")):
        col = C[c][0]; d.zona(28, y, 744, 148, t, c); d.text(400, y + 134, peu, 14, pes=600)
        d.caixa(330, y + 40, 140, 70, FONS, col, 9, 2.4)
    d.text(400, 130, "Squid", 16, BLAU, pes=700); d.text(400, 150, "3128", 13, SUAU, mono=True); d.text(400, 294, "Nginx, HAProxy", 15, TARONJA, pes=700); d.text(400, 314, "443", 13, SUAU, mono=True)
    for dy in (-20, 20):
        d.pc(110, 138 + dy, BLAU); d.linia([(140, 138 + dy), (326, 138 + dy * .5)], BLAU, 2.6, fletxa=True)
    d.linia([(474, 138), (620, 138)], BLAU, 3, fletxa=True); d.nuvol(670, 138); d.text(668, 144, "Internet", 13, pes=600)
    d.nuvol(110, 300); d.text(108, 306, "Internet", 13, pes=600); d.linia([(152, 300), (326, 300)], TARONJA, 3, fletxa=True)
    for dy, n in ((-22, "web01"), (26, "web02")):
        d.servidor(640, 300 + dy, TARONJA); d.text(674, 305 + dy, n, 14, anc="start", pes=700); d.linia([(474, 300 + dy * .5), (612, 300 + dy)], TARONJA, 2.6, fletxa=True)
    d.nota(390, "Darrere d'un proxy invers, els servidors no han de ser accessibles directament: si ho són, no protegeix de res.")
    return d


def disponibilitat():
    d = Dibuix("serie-paral-lel", 430, "En sèrie es perd, en paral·lel es guanya",
        "Dos components del 99 per cent en sèrie donen un 98,01 per cent. En paral·lel donen un 99,99 per cent. Si davant hi ha un sol repartidor del 99,9 per cent, el conjunt baixa al 99,89 per cent.")
    def fila(y, t, c, res, tall, peu):
        d.zona(28, y, 744, 104, t, c); d.text(686, y + 52, res, 22, C[c][0], pes=700); d.text(686, y + 74, tall, 13, SUAU); d.text(42, y + 92, peu, 13, SUAU, "start")
    fila(62, "En sèrie: calen tots dos", "v", "98,01 %", "174 h de tall l'any", "0,99 × 0,99"); fila(178, "En paral·lel: n'hi ha prou amb un", "t", "99,99 %", "53 min l'any", "1 − 0,01 × 0,01"); fila(294, "El repartidor també compta", "o", "99,89 %", "9,6 h l'any", "0,999 × 0,9999")
    def nus(x, y, t, c): d.bloc(x, y, 84, 28, t, c=c, mida=14)
    d.linia([(300, 122), (590, 122)], TINTA, 2.6, fletxa=True); nus(380, 122, "99 %", "v"); nus(500, 122, "99 %", "v")
    for x0, y, b in ((300, 236, 0), (420, 352, 1)):
        d.linia([(x0, y), (x0 + 30, y), (x0 + 30, y - 22), (x0 + 160, y - 22), (x0 + 160, y), (610, y)], TINTA, 2.6, fletxa=True); d.linia([(x0 + 30, y), (x0 + 30, y + 22), (x0 + 160, y + 22), (x0 + 160, y)], TINTA, 2.6)
        nus(x0 + 95, y - 22, "99 %", "t"); nus(x0 + 95, y + 22, "99 %", "t")
    d.linia([(280, 352), (420, 352)], TINTA, 2.6); nus(350, 352, "99,9 %", "o")
    d.text(400, 418, "Només val si les fallades són independents: dos servidors al mateix endoll cauen junts.", 14, pes=600)
    return d


def vip():
    d = Dibuix("ip-flotant", 440, "L'adreça que canvia de mans",
        "Dos servidors comparteixen l'adreça flotant 172.16.0.100. En marxa normal la té web01. Quan el servei web de web01 cau, la comprovació falla i web02 agafa l'adreça. Els clients no han de canviar res.")
    for x, t, c, viu in ((28, "Normal", "t", 1), (412, "El web de web01 ha caigut", "o", 0)):
        d.zona(x, 62, 360, 266, t, c); m = x + 180
        d.pc(m, 116, BLAU); d.etiqueta(m, 166, "172.16.0.100", C[c][0], FONS, 15, mono=True)
        for i, n in enumerate(("web01", "web02")):
            sx = x + 92 + i * 176; actiu = (i == 0) == bool(viu)
            d.servidor(sx, 252, TEAL if actiu else SUAU); d.text(sx, 296, n, 15, pes=700); d.text(sx, 316, "té l'adreça" if actiu else ("esperant" if viu else "sense servei"), 13, TEAL if actiu else SUAU, pes=600)
            if actiu: d.linia([(m, 182), (sx, 222)], TEAL, 3, fletxa=True)
        d.linia([(m, 138), (m, 150)], BLAU, 2.6)
    d.linia([(148, 252), (268, 252)], SUAU, 2.2, ratlla="5 4", doble=True); d.text(208, 244, "«sóc viu»", 13, SUAU)
    d.creu(504, 238)
    d.nota(346, "La comprovació ha de mirar el servei, no només si la màquina respon.", "Una màquina engegada amb el web aturat continuaria tenint l'adreça, i ningú no veuria la pàgina.", "El tall dura el que es triga a detectar-ho més el canvi: uns quants segons.")
    return d


def figures():
    d = Dibuix("figures-rgpd", 440, "Qui és qui en el tractament de dades",
        "La persona interessada dona les dades al responsable, que decideix per què i com es tracten. L'encarregat les tracta per compte del responsable amb un contracte. El delegat assessora i l'autoritat de control supervisa.")
    d.persona(104, 186, BLAU); d.text(104, 228, "Persona interessada", 15, pes=700); d.text(104, 248, "de qui són les dades", 13, SUAU)
    d.bloc(400, 196, 200, 96, "Responsable", "decideix per què", "i com es tracten", c="t")
    d.bloc(680, 196, 176, 96, "Encarregat", "les tracta per", "compte del responsable", c="o")
    d.linia([(190, 180), (296, 180)], BLAU, 3, fletxa=True); d.text(243, 170, "dades", 13, BLAU, pes=600); d.linia([(296, 212), (190, 212)], TEAL, 3, fletxa=True); d.text(243, 232, "1 mes", 13, TEAL, pes=700); d.text(243, 248, "per respondre", 13, SUAU)
    d.linia([(504, 196), (588, 196)], TARONJA, 3, fletxa=True); d.text(546, 184, "contracte", 13, TARONJA, pes=600)
    d.bloc(400, 92, 250, 48, "Delegat de protecció de dades", "assessora i vigila", c="l", mida=14); d.linia([(400, 118), (400, 144)], LILA, 2.4, fletxa=True)
    d.bloc(400, 316, 250, 48, "Autoritat de control", "AEPD · APDCAT", c="v", mida=14); d.linia([(400, 246), (400, 288)], VERMELL, 2.6, fletxa=True); d.text(412, 272, "bretxa amb risc: 72 h", 13, VERMELL, "start", 600)
    d.nota(362, "Una gestoria que fa les nòmines, o una empresa que allotja el web, són encarregades: cal un contracte.", "Encarregar la feina no treu la responsabilitat de triar bé i de comprovar-ho.")
    return d


desa(claus, copies, zones, filtre, proxys, disponibilitat, vip, figures)

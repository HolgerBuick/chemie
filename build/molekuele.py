#!/usr/bin/env python3
"""Erzeugt daten/molekuele.json. Braucht RDKit (pip install rdkit). Aufruf: python3 build/molekuele.py

Neue Verbindung: eine Zeile in LISTE (Formel als SMILES), dann neu erzeugen und im Baukasten `python3 inhalte/bau.py`.
Kennungen nie umbenennen und die Reihenfolge der Atome nicht ändern: Der Baukasten verweist darauf (UEBERGABE.md)."""
import json, math, os
from rdkit import Chem
from rdkit.Chem import AllChem, rdMolDescriptors

ZIEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'daten', 'molekuele.json')

GRUPPEN = [('luft', 'Luft und Gase'), ('alltag', 'Küche und Haushalt'), ('brennstoffe', 'Brennstoffe'),
           ('zucker', 'Zucker'), ('aminos', 'Aminosäuren'), ('koerper', 'Im Körper'), ('wirkstoffe', 'Wirkstoffe'), ('kristalle', 'Kristalle')]

# Kennung, Name, weitere Namen, Gruppe, PubChem-Nummer (für MolView; nur geprüfte eintragen: zur Struktur passend bei PubChem oder Wikidata), SMILES, Text
LISTE = [
 ('wasser', 'Wasser', [], 'alltag', 962, 'O', 'Zwei Wasserstoffatome und ein Sauerstoffatom, gewinkelt angeordnet.'),
 ('kohlendioxid', 'Kohlendioxid', [], 'luft', 280, 'C(=O)=O', 'Entsteht beim Verbrennen und Atmen. Gestreckt gebaut.'),
 ('sauerstoff', 'Sauerstoffgas', [], 'luft', 977, 'O=O', 'So kommt Sauerstoff in der Luft vor: immer zu zweit.'),
 ('stickstoff', 'Stickstoffgas', [], 'luft', 947, 'N#N', 'Fast vier Fünftel der Luft. Die Dreifachbindung hält sehr fest.'),
 ('wasserstoff', 'Wasserstoffgas', [], 'luft', 783, '[H][H]', 'Das leichteste Gas. Verbrennt zu Wasser.'),
 ('ozon', 'Ozon', [], 'luft', 24823, '[O-][O+]=O', 'Drei Sauerstoffatome. Weit oben schützt es vor UV-Licht, unten reizt es die Lunge.'),
 ('kohlenmonoxid', 'Kohlenmonoxid', [], 'luft', 281, '[C-]#[O+]', 'Giftig und ohne Geruch. Entsteht, wenn beim Verbrennen die Luft knapp ist.'),
 ('stickstoffmonoxid', 'Stickstoffmonoxid', [], 'luft', 145068, '[N]=O', 'Entsteht in Motoren. Im Körper stellt es als Botenstoff die Blutgefäße weit.'),
 ('lachgas', 'Lachgas', ['Distickstoffmonoxid'], 'luft', 948, '[N-]=[N+]=O', 'Wird als leichtes Betäubungsmittel verwendet und wirkt als Treibhausgas.'),
 ('schwefeldioxid', 'Schwefeldioxid', [], 'luft', 1119, 'O=S=O', 'Stechend riechendes Gas, etwa aus Vulkanen und Kohle.'),
 ('ammoniak', 'Ammoniak', [], 'alltag', 222, 'N', 'Stechend riechendes Gas, Ausgangsstoff für Dünger.'),
 ('salzsaeure', 'Chlorwasserstoff', ['Salzsäure'], 'koerper', 313, 'Cl', 'In Wasser gelöst: Salzsäure, wie im Magen.'),
 ('wasserstoffperoxid', 'Wasserstoffperoxid', [], 'alltag', 784, 'OO', 'Bleicht und tötet Keime.'),
 ('essigsaeure', 'Essigsäure', ['Ethansäure'], 'alltag', 176, 'CC(=O)O', 'Macht Essig sauer.'),
 ('ethanol', 'Ethanol', ['Alkohol', 'Trinkalkohol'], 'alltag', 702, 'CCO', 'Der Alkohol in Getränken. Entsteht beim Gären von Zucker.'),
 ('aceton', 'Aceton', ['Propanon'], 'alltag', 180, 'CC(=O)C', 'Lösungsmittel, etwa im Nagellackentferner.'),
 ('glycerin', 'Glycerin', ['Glycerol'], 'alltag', 753, 'OCC(O)CO', 'Süßlich und zäh. Steckt in Cremes und ist der Grundbaustein der Fette.'),
 ('saccharose', 'Haushaltszucker', ['Saccharose'], 'zucker', 5988, 'C([C@@H]1[C@H]([C@@H]([C@H]([C@H](O1)O[C@]2([C@H]([C@@H]([C@H](O2)CO)O)O)CO)O)O)O)O', 'Ein Traubenzucker und ein Fruchtzucker, zu einem Molekül verbunden.'),
 ('zitronensaeure', 'Zitronensäure', [], 'alltag', 311, 'OC(=O)CC(O)(C(=O)O)CC(=O)O', 'Macht Zitronen sauer. Kommt in jeder Zelle vor.'),
 ('vanillin', 'Vanillin', [], 'alltag', 1183, 'O=Cc1ccc(O)c(OC)c1', 'Der wichtigste Geschmacksstoff der Vanille.'),
 ('menthol', 'Menthol', [], 'alltag', 16666, 'CC(C)[C@@H]1CC[C@@H](C)C[C@H]1O', 'Aus Pfefferminze. Fühlt sich kühl an.'),
 ('capsaicin', 'Capsaicin', [], 'alltag', 1548943, 'COc1cc(CNC(=O)CCCC/C=C/C(C)C)ccc1O', 'Macht Chili scharf.'),
 ('methan', 'Methan', [], 'brennstoffe', 297, 'C', 'Hauptbestandteil von Erdgas. Die vier Wasserstoffe bilden ein Tetraeder.'),
 ('ethan', 'Ethan', [], 'brennstoffe', 6324, 'CC', 'Zwei Kohlenstoffatome. Kommt im Erdgas vor.'),
 ('propan', 'Propan', [], 'brennstoffe', 6334, 'CCC', 'Gas für Campingkocher und Grill.'),
 ('butan', 'Butan', [], 'brennstoffe', 7843, 'CCCC', 'Gas im Feuerzeug.'),
 ('octan', 'Octan', [], 'brennstoffe', 356, 'CCCCCCCC', 'Eine Kette aus acht Kohlenstoffatomen, Bestandteil von Benzin.'),
 ('methanol', 'Methanol', [], 'brennstoffe', 887, 'CO', 'Der einfachste Alkohol. Giftig.'),
 ('ethen', 'Ethen', ['Ethylen'], 'brennstoffe', 6325, 'C=C', 'Aus ihm macht man den Kunststoff Polyethylen. Lässt auch Obst reifen.'),
 ('ethin', 'Ethin', ['Acetylen'], 'brennstoffe', 6326, 'C#C', 'Verbrennt sehr heiß, zum Schweißen.'),
 ('benzol', 'Benzol', [], 'brennstoffe', 241, 'c1ccccc1', 'Ein Ring aus sechs Kohlenstoffatomen.'),
 ('harnstoff', 'Harnstoff', [], 'koerper', 1176, 'C(=O)(N)N', 'So scheidet der Körper überschüssigen Stickstoff aus.'),
 ('glucose', 'Traubenzucker', ['Glucose'], 'zucker', 64689, 'OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O', 'Der wichtigste Brennstoff der Zellen. Im Blut gemessen als Blutzucker.'),
 ('milchsaeure', 'Milchsäure', [], 'koerper', 107689, 'C[C@H](O)C(=O)O', 'Entsteht im Muskel bei starker Anstrengung und in Joghurt.'),
 ('glycin', 'Glycin', [], 'aminos', 750, 'NCC(=O)O', 'Die kleinste Aminosäure, ein Baustein der Eiweiße.'),
 ('alanin', 'Alanin', [], 'aminos', 5950, 'C[C@H](N)C(=O)O', 'Eine einfache Aminosäure, ein Baustein der Eiweiße.'),
 ('adenin', 'Adenin', [], 'koerper', 190, 'Nc1ncnc2[nH]cnc12', 'Eine der vier Basen der DNA, der Buchstabe A.'),
 ('thymin', 'Thymin', [], 'koerper', 1135, 'Cc1c[nH]c(=O)[nH]c1=O', 'Eine der vier Basen der DNA, der Buchstabe T.'),
 ('guanin', 'Guanin', [], 'koerper', 135398634, 'Nc1nc2[nH]cnc2c(=O)[nH]1', 'Eine der vier Basen der DNA, der Buchstabe G.'),
 ('cytosin', 'Cytosin', [], 'koerper', 597, 'Nc1cc[nH]c(=O)n1', 'Eine der vier Basen der DNA, der Buchstabe C.'),
 ('atp', 'ATP', ['Adenosintriphosphat'], 'koerper', 5957, 'Nc1ncnc2c1ncn2[C@@H]1O[C@H](COP(=O)(O)OP(=O)(O)OP(=O)(O)O)[C@@H](O)[C@H]1O', 'Die Energiewährung der Zellen.'),
 ('cholesterin', 'Cholesterin', ['Cholesterol'], 'koerper', 5997, 'C[C@H](CCCC(C)C)[C@H]1CC[C@@H]2[C@@]1(CC[C@H]3[C@H]2CC=C4[C@@]3(CC[C@@H](C4)O)C)C', 'Teil jeder Zellwand und Vorstufe mehrerer Hormone.'),
 ('adrenalin', 'Adrenalin', ['Epinephrin'], 'koerper', 5816, 'CNC[C@H](O)c1ccc(O)c(O)c1', 'Stresshormon: Herz und Atmung werden schneller.'),
 ('dopamin', 'Dopamin', [], 'koerper', 681, 'NCCc1ccc(O)c(O)c1', 'Botenstoff im Gehirn für Antrieb, Belohnung und Bewegung.'),
 ('serotonin', 'Serotonin', [], 'koerper', 5202, 'NCCc1c[nH]c2ccc(O)cc12', 'Botenstoff, wirkt auf Stimmung, Schlaf und Darm.'),
 ('testosteron', 'Testosteron', [], 'koerper', 6013, 'C[C@]12CC[C@H]3[C@H]([C@@H]1CC[C@@H]2O)CCC4=CC(=O)CC[C@]34C', 'Geschlechtshormon, vor allem aus den Hoden.'),
 ('estradiol', 'Estradiol', ['Östradiol'], 'koerper', 5757, 'C[C@]12CC[C@@H]3c4ccc(O)cc4CC[C@H]3[C@@H]1CC[C@@H]2O', 'Geschlechtshormon, vor allem aus den Eierstöcken.'),
 ('vitamin-c', 'Vitamin C', ['Ascorbinsäure'], 'koerper', 54670067, 'OC[C@H](O)[C@H]1OC(=O)C(O)=C1O', 'Braucht der Körper für festes Bindegewebe. Er kann es nicht selbst herstellen.'),
 ('koffein', 'Koffein', ['Coffein'], 'wirkstoffe', 2519, 'Cn1c(=O)c2c(ncn2C)n(C)c1=O', 'Der Wachmacher in Kaffee und Tee.'),
 ('nikotin', 'Nikotin', [], 'wirkstoffe', 89594, 'CN1CCC[C@H]1c1cccnc1', 'Aus Tabak. Macht schnell abhängig.'),
 ('aspirin', 'Aspirin', ['Acetylsalicylsäure', 'ASS'], 'wirkstoffe', 2244, 'CC(=O)Oc1ccccc1C(=O)O', 'Gegen Schmerzen und Fieber, hemmt auch das Verklumpen des Bluts.'),
 ('paracetamol', 'Paracetamol', [], 'wirkstoffe', 1983, 'CC(=O)Nc1ccc(O)cc1', 'Gegen Schmerzen und Fieber. Zu viel davon schadet der Leber.'),
 ('ibuprofen', 'Ibuprofen', [], 'wirkstoffe', 39912, 'CC(C)Cc1ccc([C@H](C)C(=O)O)cc1', 'Gegen Schmerzen, Fieber und Entzündungen.'),
 ('penicillin', 'Penicillin G', ['Benzylpenicillin'], 'wirkstoffe', 5904, 'CC1(C)S[C@@H]2[C@H](NC(=O)Cc3ccccc3)C(=O)N2[C@H]1C(=O)O', 'Das erste Antibiotikum, aus einem Schimmelpilz.'),
 ('fructose', 'Fruchtzucker', ['Fructose', 'Fruktose'], 'zucker', None, 'OC[C@H]1O[C@](O)(CO)[C@@H](O)[C@@H]1O', 'Süßester Zucker im Obst und Honig. Hier als Fünfring, so wie er im Haushaltszucker steckt.'),
 ('galactose', 'Galactose', ['Galaktose', 'Schleimzucker'], 'zucker', None, 'OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@H]1O', 'Fast wie Traubenzucker, nur eine OH-Gruppe zeigt anders. Ein Teil des Milchzuckers.'),
 ('mannose', 'Mannose', [], 'zucker', None, 'OC[C@H]1O[C@@H](O)[C@@H](O)[C@@H](O)[C@@H]1O', 'Ein Verwandter des Traubenzuckers, der in vielen Zuckerketten auf Eiweißen sitzt.'),
 ('ribose', 'Ribose', [], 'zucker', None, 'OC[C@H]1O[C@@H](O)[C@H](O)[C@@H]1O', 'Zucker mit fünf Kohlenstoffatomen, Teil von RNA und ATP.'),
 ('desoxyribose', 'Desoxyribose', ['2-Desoxyribose'], 'zucker', None, 'OC[C@H]1O[C@@H](O)C[C@@H]1O', 'Ribose mit einem Sauerstoffatom weniger. Der Zucker in der DNA.'),
 ('lactose', 'Milchzucker', ['Lactose', 'Laktose'], 'zucker', None, 'OC[C@H]1O[C@@H](O[C@@H]2[C@@H](CO)O[C@@H](O)[C@H](O)[C@H]2O)[C@H](O)[C@@H](O)[C@H]1O', 'Galactose und Traubenzucker, zu einem Molekül verbunden.'),
 ('maltose', 'Malzzucker', ['Maltose'], 'zucker', None, 'OC[C@H]1O[C@H](O[C@@H]2[C@@H](CO)O[C@@H](O)[C@H](O)[C@H]2O)[C@H](O)[C@@H](O)[C@@H]1O', 'Zwei Traubenzucker. Entsteht beim Abbau von Stärke.'),
 ('valin', 'Valin', ['L-Valin'], 'aminos', None, 'N[C@@H](C(C)C)C(=O)O', 'Unpolar, mit verzweigter Seitenkette. Der Körper muss es mit der Nahrung bekommen.'),
 ('leucin', 'Leucin', ['L-Leucin'], 'aminos', None, 'N[C@@H](CC(C)C)C(=O)O', 'Unpolar, verzweigt. Unentbehrlich und wichtig für den Muskelaufbau.'),
 ('isoleucin', 'Isoleucin', ['L-Isoleucin'], 'aminos', None, 'N[C@H](C(=O)O)[C@@H](C)CC', 'Wie Leucin, nur anders verzweigt. Unentbehrlich.'),
 ('prolin', 'Prolin', ['L-Prolin'], 'aminos', None, 'OC(=O)[C@@H]1CCCN1', 'Die Seitenkette bildet mit dem Stickstoff einen Ring. Häufig im Kollagen.'),
 ('methionin', 'Methionin', ['L-Methionin'], 'aminos', None, 'N[C@@H](CCSC)C(=O)O', 'Enthält Schwefel. Mit ihr beginnt fast jedes neue Eiweiß. Unentbehrlich.'),
 ('phenylalanin', 'Phenylalanin', ['L-Phenylalanin'], 'aminos', None, 'N[C@@H](Cc1ccccc1)C(=O)O', 'Trägt einen Benzolring. Unentbehrlich.'),
 ('tryptophan', 'Tryptophan', ['L-Tryptophan'], 'aminos', None, 'N[C@@H](Cc1c[nH]c2ccccc12)C(=O)O', 'Die größte Aminosäure. Daraus entsteht Serotonin. Unentbehrlich.'),
 ('serin', 'Serin', ['L-Serin'], 'aminos', None, 'N[C@@H](CO)C(=O)O', 'Polar, mit einer OH-Gruppe an der Seitenkette.'),
 ('threonin', 'Threonin', ['L-Threonin'], 'aminos', None, 'N[C@H](C(=O)O)[C@@H](C)O', 'Polar, mit OH-Gruppe. Unentbehrlich.'),
 ('cystein', 'Cystein', ['L-Cystein'], 'aminos', None, 'N[C@@H](CS)C(=O)O', 'Enthält Schwefel. Zwei Cysteine können eine Disulfidbrücke bilden.'),
 ('tyrosin', 'Tyrosin', ['L-Tyrosin'], 'aminos', None, 'N[C@@H](Cc1ccc(O)cc1)C(=O)O', 'Ausgangsstoff für Dopamin, Adrenalin und Schilddrüsenhormone.'),
 ('asparagin', 'Asparagin', ['L-Asparagin'], 'aminos', None, 'N[C@@H](CC(N)=O)C(=O)O', 'Polar. Trägt in Eiweißen oft Zuckerketten.'),
 ('glutamin', 'Glutamin', ['L-Glutamin'], 'aminos', None, 'N[C@@H](CCC(N)=O)C(=O)O', 'Die häufigste freie Aminosäure im Blut, ein Transporter für Stickstoff.'),
 ('asparaginsaeure', 'Asparaginsäure', ['Aspartat', 'L-Asparaginsäure'], 'aminos', None, 'N[C@@H](CC(=O)O)C(=O)O', 'Sauer. Im Körper meist geladen, dann heißt sie Aspartat.'),
 ('glutaminsaeure', 'Glutaminsäure', ['Glutamat', 'L-Glutaminsäure'], 'aminos', None, 'N[C@@H](CCC(=O)O)C(=O)O', 'Sauer. Als Glutamat ein Botenstoff im Gehirn und ein Geschmacksverstärker.'),
 ('lysin', 'Lysin', ['L-Lysin'], 'aminos', None, 'N[C@@H](CCCCN)C(=O)O', 'Basisch, mit langer Seitenkette. Unentbehrlich.'),
 ('arginin', 'Arginin', ['L-Arginin'], 'aminos', None, 'N[C@@H](CCCNC(=N)N)C(=O)O', 'Basisch. Daraus entsteht Stickstoffmonoxid.'),
 ('histidin', 'Histidin', ['L-Histidin'], 'aminos', None, 'N[C@@H](Cc1c[nH]cn1)C(=O)O', 'Trägt einen Ring mit zwei Stickstoffatomen. Daraus entsteht Histamin.'),
]

NAMEN = {'H': 'Wasserstoff', 'C': 'Kohlenstoff', 'N': 'Stickstoff', 'O': 'Sauerstoff', 'S': 'Schwefel', 'P': 'Phosphor', 'Cl': 'Chlor', 'Na': 'Natrium'}
# Farben wie im Chemieunterricht (CPK); r = Kugel im Kugel-Stab-Bild, voll = Van-der-Waals-Radius, beides in Ångström
ELEMENTE = {'H': ('#f2f2f2', .25, 1.20), 'C': ('#555b66', .38, 1.70), 'N': ('#3d63dd', .37, 1.55), 'O': ('#e0412f', .36, 1.52),
            'S': ('#e3c21c', .45, 1.80), 'P': ('#f08a24', .45, 1.80), 'Cl': ('#45b34a', .45, 1.75), 'Na': ('#9a5fd0', .50, 1.60)}


def formel(elemente):
    """Hill-Schreibweise mit tiefgestellten Zahlen"""
    z = {}
    for e in elemente: z[e] = z.get(e, 0) + 1
    r = (['C'] + (['H'] if 'H' in z else []) if 'C' in z else []) + sorted(k for k in z if 'C' not in z or k not in 'CH')
    return ''.join(k + (str(z[k]).translate(str.maketrans('0123456789', '₀₁₂₃₄₅₆₇₈₉')) if z[k] > 1 else '') for k in r)


# Übliche Schreibweise, wo die Hill-Formel ungewohnt wäre
ANDERS = {'ammoniak': 'NH₃', 'salzsaeure': 'HCl', 'harnstoff': 'CH₄N₂O', 'stickstoffmonoxid': 'NO', 'lachgas': 'N₂O', 'kochsalz': 'NaCl', 'schwefeldioxid': 'SO₂'}


def ausrichten(p):
    """Mitte in den Ursprung, längste Ausdehnung quer, zweitlängste hoch, flachste zum Betrachter."""
    import numpy as np
    p = np.array(p, float); p -= p.mean(0)
    if len(p) > 1:
        _, _, v = np.linalg.svd(p, full_matrices=True)
        if np.linalg.det(v) < 0: v[2] *= -1          # nur drehen, nie spiegeln
        p = p @ v.T
    return p


def rechne(kennung, smiles):
    m = Chem.AddHs(Chem.MolFromSmiles(smiles))
    p = AllChem.ETKDGv3(); p.randomSeed = 7
    n = 1 if m.GetNumAtoms() < 4 else 60
    ids = list(AllChem.EmbedMultipleConfs(m, n, p))
    assert ids, kennung
    if AllChem.MMFFHasAllMoleculeParams(m): r = AllChem.MMFFOptimizeMoleculeConfs(m, maxIters=2000)
    else: r = AllChem.UFFOptimizeMoleculeConfs(m, maxIters=2000)
    beste = min(range(len(ids)), key=lambda i: r[i][1])
    lage = m.GetConformer(ids[beste]).GetPositions()
    Chem.Kekulize(m, clearAromaticFlags=True)
    atome = [a.GetSymbol() for a in m.GetAtoms()]
    bind = [[b.GetBeginAtomIdx(), b.GetEndAtomIdx(), int(b.GetBondTypeAsDouble())] for b in m.GetBonds()]
    return atome, lage, bind


# Kleine Moleküle, bei denen die Näherung ungenau ist: gemessene Werte (Länge in Å, Winkel in Grad)
def gewinkelt(l, grad):
    h = math.radians(grad / 2)
    return [(0, 0, 0), (l * math.sin(h), -l * math.cos(h), 0), (-l * math.sin(h), -l * math.cos(h), 0)]
def zwei(l): return {0: (-l / 2, 0, 0), 1: (l / 2, 0, 0)}
GEMESSEN = {
    'sauerstoff': zwei(1.208), 'stickstoff': zwei(1.098), 'wasserstoff': zwei(.741), 'salzsaeure': zwei(1.275),
    'stickstoffmonoxid': zwei(1.151), 'kohlenmonoxid': zwei(1.128),
    'kohlendioxid': {0: (0, 0, 0), 1: (1.163, 0, 0), 2: (-1.163, 0, 0)},
    'lachgas': {0: (-1.128, 0, 0), 1: (0, 0, 0), 2: (1.184, 0, 0)},
    'ozon': {1: (0, 0, 0), 0: gewinkelt(1.278, 116.8)[1], 2: gewinkelt(1.278, 116.8)[2]},
    'schwefeldioxid': {1: (0, 0, 0), 0: gewinkelt(1.432, 119.3)[1], 2: gewinkelt(1.432, 119.3)[2]},
}


def gitter(art):
    """Ausschnitte aus Kristallen. Die Atome sind von Hand geordnet, nicht gerechnet."""
    a, atome, lage, bind = 0, [], [], []
    if art == 'kochsalz':
        for x in range(3):
            for y in range(3):
                for z in range(3):
                    atome.append('Na' if (x + y + z) % 2 else 'Cl'); lage.append((x * 2.82, y * 2.82, z * 2.82))
        laenge = 2.82
    elif art == 'diamant':
        g = 3.567; fz = [(0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0)]
        punkte = {tuple(round(c * 4) for c in (i + f[0] + s, j + f[1] + s, k + f[2] + s))
                  for i in range(-1, 3) for j in range(-1, 3) for k in range(-1, 3) for f in fz for s in (0, .25)}
        p = sorted(q for q in punkte if all(0 <= c <= 8 for c in q))
        # Atome, die im Ausschnitt nur an einem Nachbarn hängen, weglassen
        while True:
            n = [sum(sum((a_ - b_) ** 2 for a_, b_ in zip(q, r)) == 3 for r in p) for q in p]
            if min(n) >= 2: break
            p = [q for q, k in zip(p, n) if k >= 2]
        atome = ['C'] * len(p); lage = [tuple(c * g / 4 for c in q) for q in p]; laenge = g * math.sqrt(3) / 4
    else:  # graphit: drei Schichten Sechsecke
        l = 1.42; pts = []
        for schicht in range(3):
            eins = set()
            for i in range(3):
                for j in range(3):
                    mx = (i + j / 2) * l * math.sqrt(3) + (l * math.sqrt(3) / 2 if schicht == 1 else 0); my = j * l * 1.5
                    for w in range(6):
                        eins.add((round(mx + l * math.sin(w * math.pi / 3), 3), round(my + l * math.cos(w * math.pi / 3), 3)))
            pts += [(x, y, schicht * 3.35) for x, y in sorted(eins)]
        atome = ['C'] * len(pts); lage = pts; laenge = l
    for i in range(len(lage)):
        for j in range(i + 1, len(lage)):
            if abs(math.dist(lage[i], lage[j]) - laenge) < .05: bind.append([i, j, 1])
    return atome, lage, bind


KRISTALLE = [
 ('kochsalz', 'Kochsalz', ['Natriumchlorid', 'Salz'], None, 'NaCl', 'Ein Ausschnitt aus dem Kristall: Natrium und Chlor wechseln sich ab. Die Stäbe zeigen nur, wer neben wem sitzt.'),
 ('diamant', 'Diamant', [], None, 'C', 'Jedes Kohlenstoffatom hält vier Nachbarn. Darum ist Diamant so hart. Ein kleiner Ausschnitt.'),
 ('graphit', 'Graphit', [], None, 'C', 'Schichten aus Sechsecken, die leicht übereinander gleiten. Darum schreibt ein Bleistift. Ein kleiner Ausschnitt.'),
]


def eintrag(kennung, name, auch, gruppe, pubchem, text, atome, lage, bind, f, dreh=True):
    lage = ausrichten(lage) if dreh else lage
    if not dreh:
        import numpy as np
        lage = np.array(lage) - np.array(lage).mean(0)
    d = {'id': kennung, 'name': name, 'auch': auch, 'formel': f, 'gruppe': gruppe, 'text': text,
         'atome': [[e, *(round(float(c), 3) + 0.0 for c in q)] for e, q in zip(atome, lage)], 'bindungen': bind}
    if pubchem: d['pubchem'] = pubchem
    return d


def baue():
    liste = []
    for kennung, name, auch, gruppe, cid, smiles, text in LISTE:
        atome, lage, bind = rechne(kennung, smiles)
        if kennung in GEMESSEN: lage = [GEMESSEN[kennung][i] for i in range(len(atome))]
        liste.append(eintrag(kennung, name, auch, gruppe, cid, text, atome, lage, bind, ANDERS.get(kennung) or formel(atome), dreh=kennung not in GEMESSEN and kennung != 'wasser'))
        if kennung == 'wasser':   # Winkel nach unten geöffnet, wie im Schulbuch
            liste[-1]['atome'] = [['O', 0, .39, 0], ['H', .757, -.196, 0], ['H', -.757, -.196, 0]]
    for kennung, name, auch, cid, f, text in KRISTALLE:
        atome, lage, bind = gitter(kennung)
        liste.append(eintrag(kennung, name, auch, 'kristalle', cid, text, atome, lage, bind, f, dreh=False))
    assert len({d['id'] for d in liste}) == len(liste)
    return {'gruppen': [{'id': i, 'name': n} for i, n in GRUPPEN],
            'elemente': {e: {'name': NAMEN[e], 'farbe': f, 'r': r, 'voll': v} for e, (f, r, v) in ELEMENTE.items()},
            'verbindungen': liste}


if __name__ == '__main__':
    d = baue()
    with open(ZIEL, 'w') as f:
        zeile = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
        f.write('{"gruppen":' + zeile(d['gruppen']) + ',\n"elemente":' + zeile(d['elemente']) + ',\n"verbindungen":[\n' + ',\n'.join(map(zeile, d['verbindungen'])) + '\n]}\n')
    print(len(d['verbindungen']), 'Verbindungen,', sum(len(v['atome']) for v in d['verbindungen']), 'Atome,', os.path.getsize(ZIEL) // 1024, 'kB')

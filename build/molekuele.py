#!/usr/bin/env python3
"""Erzeugt daten/molekuele.json. Braucht RDKit (pip install rdkit). Aufruf: python3 build/molekuele.py

Neue Verbindung: eine Zeile in LISTE (Formel als SMILES), dann neu erzeugen und in der Konsole `python3 inhalte/bau.py`.
Kennungen nie umbenennen und die Reihenfolge der Atome nicht ändern: Die Konsole verweist darauf (UEBERGABE.md)."""
import json, math, os
from rdkit import Chem
from rdkit.Chem import AllChem, rdMolDescriptors

ZIEL = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'daten', 'molekuele.json')

GRUPPEN = [('luft', 'Luft und Gase'), ('alltag', 'Küche und Haushalt'), ('brennstoffe', 'Brennstoffe'),
           ('zucker', 'Zucker'), ('aminos', 'Aminosäuren'), ('koerper', 'Im Körper'), ('stoffwechsel', 'Stoffwechsel'), ('vitamine', 'Vitamine und Helfer'), ('botenstoffe', 'Botenstoffe'), ('wirkstoffe', 'Wirkstoffe'), ('kristalle', 'Kristalle')]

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
 ('brenztraubensaeure', 'Brenztraubensäure', ['Pyruvat'], 'stoffwechsel', 1060, 'CC(=O)C(=O)O', 'Endprodukt der Glykolyse, ein zentraler Knotenpunkt des Stoffwechsels.'),
 ('glucose-6-phosphat', 'Glucose-6-phosphat', ['Glukose-6-phosphat'], 'stoffwechsel', None, 'O=P(O)(O)OC[C@H]1O[C@@H](O)[C@H](O)[C@@H](O)[C@@H]1O', 'Erster Schritt: Traubenzucker bekommt eine Phosphatgruppe und bleibt so in der Zelle.'),
 ('fructose-6-phosphat', 'Fructose-6-phosphat', ['Fruktose-6-phosphat'], 'stoffwechsel', 69507, 'C([C@H]([C@H]([C@@H](C(=O)CO)O)O)O)OP(=O)(O)O', 'Zwischenstufe der Glykolyse, aus Glucose-6-phosphat umgebaut.'),
 ('fructose-1-6-bisphosphat', 'Fructose-1,6-bisphosphat', ['Fruktose-1,6-bisphosphat'], 'stoffwechsel', 10267, 'C([C@@H]1[C@H]([C@@H]([C@](O1)(COP(=O)(O)O)O)O)O)OP(=O)(O)O', 'Zucker mit zwei Phosphatgruppen, wird in der Glykolyse in zwei Hälften gespalten.'),
 ('fructose-2-6-bisphosphat', 'Fructose-2,6-bisphosphat', ['Fruktose-2,6-bisphosphat'], 'stoffwechsel', 105021, 'C([C@@H]1[C@H]([C@@H]([C@](O1)(CO)OP(=O)(O)O)O)O)OP(=O)(O)O', 'Ein Signalstoff, der die Glykolyse in der Leber antreibt.'),
 ('dihydroxyacetonphosphat', 'Dihydroxyacetonphosphat', ['DHAP'], 'stoffwechsel', 668, 'C(C(=O)COP(=O)(O)O)O', 'Eine der beiden Hälften, in die der Zucker in der Glykolyse zerfällt.'),
 ('glycerinaldehyd-3-phosphat', 'Glycerinaldehyd-3-phosphat', ['Glyceraldehyd-3-phosphat'], 'stoffwechsel', 729, 'O=C[C@H](O)COP(=O)(O)O', 'Die zweite Hälfte des Zuckers, hier geht die Glykolyse weiter.'),
 ('bisphosphoglycerat-1-3', '1,3-Bisphosphoglycerat', [], 'stoffwechsel', 683, 'O=P(O)(O)OC[C@@H](O)C(=O)OP(=O)(O)O', 'Energiereiche Zwischenstufe, die ein ATP liefert.'),
 ('phosphoglycerat-3', '3-Phosphoglycerat', [], 'stoffwechsel', 724, 'O=C(O)[C@H](O)COP(=O)(O)O', 'Zwischenstufe der Glykolyse nach dem ersten ATP.'),
 ('bisphosphoglycerat-2-3', '2,3-Bisphosphoglycerat', [], 'stoffwechsel', 61, 'O=C(O)[C@@H](COP(O)(O)=O)OP(O)(O)=O', 'Hilft dem Hämoglobin in den roten Blutkörperchen, Sauerstoff abzugeben.'),
 ('phosphoenolpyruvat', 'Phosphoenolpyruvat', ['PEP'], 'stoffwechsel', 1005, 'C=C(C(=O)O)OP(=O)(O)O', 'Sehr energiereich. Liefert im letzten Schritt der Glykolyse ATP.'),
 ('glucose-1-phosphat', 'Glucose-1-phosphat', ['Glukose-1-phosphat'], 'stoffwechsel', 65533, 'C([C@@H]1[C@H]([C@@H]([C@H]([C@H](O1)OP(=O)(O)O)O)O)O)O', 'Wird beim Abbau von Glykogen abgespalten.'),
 ('udp-glucose', 'UDP-Glucose', ['UDP-Glukose'], 'stoffwechsel', 8629, 'C1=CN(C(=O)NC1=O)[C@H]2[C@@H]([C@@H]([C@H](O2)COP(=O)(O)OP(=O)(O)O[C@@H]3[C@@H]([C@H]([C@@H]([C@H](O3)CO)O)O)O)O)O', 'Aktivierter Traubenzucker, Baustein zum Aufbau von Glykogen.'),
 ('ribose-5-phosphat', 'Ribose-5-phosphat', [], 'stoffwechsel', 77982, 'C([C@H]([C@H]([C@H](C=O)O)O)O)OP(=O)(O)O', 'Zuckerbaustein für DNA, RNA und ATP.'),
 ('isocitronensaeure', 'Isocitronensäure', ['Isocitrat'], 'stoffwechsel', 1198, 'O=C(O)C[C@H](C(=O)O)[C@@H](O)C(=O)O', 'Station im Citratzyklus.'),
 ('alpha-ketoglutarsaeure', 'α-Ketoglutarsäure', ['Alpha-Ketoglutarat'], 'stoffwechsel', 51, 'O=C(O)CCC(=O)C(=O)O', 'Station im Citratzyklus und Drehscheibe für Aminosäuren.'),
 ('succinyl-coa', 'Succinyl-CoA', [], 'stoffwechsel', 92133, 'CC(C)(COP(=O)(O)OP(=O)(O)OC[C@@H]1[C@H]([C@H]([C@@H](O1)N2C=NC3=C2N=CN=C3N)O)OP(=O)(O)O)[C@H](C(=O)NCCC(=O)NCCSC(=O)CCC(=O)O)O', 'Station im Citratzyklus und Baustein für Häm.'),
 ('bernsteinsaeure', 'Bernsteinsäure', ['Succinat'], 'stoffwechsel', None, 'C(CC(=O)O)C(=O)O', 'Station im Citratzyklus.'),
 ('fumarsaeure', 'Fumarsäure', ['Fumarat'], 'stoffwechsel', None, 'C(=C/C(=O)O)\\C(=O)O', 'Station im Citratzyklus mit einer Doppelbindung.'),
 ('aepfelsaeure', 'Äpfelsäure', ['Malat'], 'stoffwechsel', None, 'O=C(O)C[C@H](O)C(=O)O', 'Station im Citratzyklus. Macht auch Äpfel sauer.'),
 ('oxalessigsaeure', 'Oxalessigsäure', ['Oxalacetat'], 'stoffwechsel', 970, 'C(C(=O)C(=O)O)C(=O)O', 'Nimmt am Anfang des Citratzyklus das Acetyl-CoA auf.'),
 ('acetyl-coa', 'Acetyl-CoA', [], 'stoffwechsel', 444493, 'CC(=O)SCCNC(=O)CCNC(=O)[C@@H](C(C)(C)COP(=O)(O)OP(=O)(O)OC[C@@H]1[C@H]([C@H]([C@@H](O1)N2C=NC3=C2N=CN=C3N)O)OP(=O)(O)O)O', 'Aktivierte Essigsäure, Eingang in den Citratzyklus.'),
 ('malonyl-coa', 'Malonyl-CoA', [], 'stoffwechsel', 644066, 'CC(C)(COP(O)(=O)OP(O)(=O)OC[C@H]1O[C@H]([C@H](O)[C@@H]1OP(O)(O)=O)n1cnc2c(N)ncnc12)[C@@H](O)C(=O)NCCC(=O)NCCSC(=O)CC(O)=O', 'Baustein, mit dem Fettsäuren verlängert werden.'),
 ('palmitoyl-coa', 'Palmitoyl-CoA', ['Acyl-CoA'], 'stoffwechsel', 644109, '[C@@H]1(N2C3=C(C(=NC=N3)N)N=C2)O[C@H](COP(OP(OCC(C)([C@H](C(NCCC(NCCSC(CCCCCCCCCCCCCCC)=O)=O)=O)O)C)(=O)O)(=O)O)[C@H]([C@H]1O)OP(O)(O)=O', 'Ein Beispiel für Acyl-CoA: eine aktivierte Fettsäure.'),
 ('mevalonsaeure', 'Mevalonsäure', ['Mevalonat'], 'stoffwechsel', 439230, 'C[C@@](O)(CCO)CC(=O)O', 'Frühe Vorstufe von Cholesterin. Hier setzen Statine an.'),
 ('acetessigsaeure', 'Acetessigsäure', ['Acetoacetat'], 'stoffwechsel', 96, 'CC(=O)CC(=O)O', 'Ein Ketonkörper, Brennstoff beim Fasten.'),
 ('hydroxybuttersaeure', 'β-Hydroxybuttersäure', ['Beta-Hydroxybutyrat'], 'stoffwechsel', None, 'C[C@@H](O)CC(=O)O', 'Der häufigste Ketonkörper im Blut.'),
 ('palmitinsaeure', 'Palmitinsäure', ['Palmitat'], 'stoffwechsel', None, 'CCCCCCCCCCCCCCCC(=O)O', 'Gesättigte Fettsäure mit 16 Kohlenstoffatomen.'),
 ('arachidonsaeure', 'Arachidonsäure', [], 'stoffwechsel', 444899, 'CCCCC/C=C\\C/C=C\\C/C=C\\C/C=C\\CCCC(=O)O', 'Ungesättigte Fettsäure, Ausgangsstoff für Entzündungsbotenstoffe.'),
 ('carbamoylphosphat', 'Carbamoylphosphat', [], 'stoffwechsel', 278, 'C(=O)(N)OP(=O)(O)O', 'Erster Schritt zum Harnstoff.'),
 ('ornithin', 'Ornithin', [], 'stoffwechsel', None, 'NCCC[C@H](N)C(O)=O', 'Trägermolekül im Harnstoffzyklus.'),
 ('citrullin', 'Citrullin', [], 'stoffwechsel', None, 'N[C@@H](CCCNC(N)=O)C(O)=O', 'Zwischenstufe im Harnstoffzyklus.'),
 ('argininobernsteinsaeure', 'Argininobernsteinsäure', ['Argininosuccinat'], 'stoffwechsel', None, 'C(C[C@@H](C(=O)O)N)CN=C(N)N[C@@H](CC(=O)O)C(=O)O', 'Zwischenstufe im Harnstoffzyklus, zerfällt zu Arginin.'),
 ('harnsaeure', 'Harnsäure', [], 'stoffwechsel', 1175, 'C12=C(NC(=O)N1)NC(=O)NC2=O', 'Abbauprodukt der Purine. Zu viel davon führt zu Gicht.'),
 ('uracil', 'Uracil', [], 'stoffwechsel', 1174, 'C1=CNC(=O)NC1=O', 'Base der RNA, der Buchstabe U.'),
 ('haem', 'Häm', ['Häm b'], 'stoffwechsel', 444098, 'C=CC1=C(C)C2=CC3=NC(=CC4=C(CCC(=O)O)C(C)=C(N4)C=C4N=C(C=C1N2)C(C)=C4C=C)C(CCC(=O)O)=C3C', 'Ring mit einem Eisenatom in der Mitte. Bindet im Blut den Sauerstoff.'),
 ('biliverdin', 'Biliverdin', [], 'stoffwechsel', 5280353, 'C=CC/1=C(C)C(=N\\C1=C(/C2=C(C)C(CCC(=O)O)=C(\\C(=C/3\\C(CCC(=O)O)=C(C)C(\\C(=C/4\\C(C)=C(C=C)C(=N4)O)\\[H])=N3)\\[H])N2)\\[H])O', 'Grünes Abbauprodukt von Häm.'),
 ('bilirubin', 'Bilirubin', [], 'stoffwechsel', 5280352, 'CC1=C(NC(=C1CCC(=O)O)CC2=C(C(=C(N2)/C=C\\3/C(=C(C(=O)N3)C)C=C)C)CCC(=O)O)/C=C\\4/C(=C(C(=O)N4)C=C)C', 'Gelbes Abbauprodukt von Häm. Staut es sich, entsteht Gelbsucht.'),
 ('kreatin', 'Kreatin', [], 'stoffwechsel', 586, 'CN(CC(=O)O)C(=N)N', 'Energiespeicher im Muskel.'),
 ('kreatinphosphat', 'Kreatinphosphat', [], 'stoffwechsel', None, 'CN(CC(=O)O)/C(=N/P(=O)(O)O)/N', 'Füllt im Muskel blitzschnell das ATP auf.'),
 ('kreatinin', 'Kreatinin', [], 'stoffwechsel', 26009888, 'CN1CC(=O)N=C1N', 'Abbauprodukt von Kreatin, Messwert für die Niere.'),
 ('vitamin-b1', 'Vitamin B1', ['Thiamin'], 'vitamine', 1130, 'CC1=C(SC=[N+]1CC2=CN=C(N=C2N)C)CCO', 'Hilft beim Verwerten von Zucker.'),
 ('vitamin-b2', 'Vitamin B2', ['Riboflavin'], 'vitamine', 493570, 'CC1=CC2=C(C=C1C)N(C3=NC(=O)NC(=O)C3=N2)C[C@@H]([C@@H]([C@@H](CO)O)O)O', 'Gelber Stoff, Baustein von FAD.'),
 ('vitamin-b3', 'Vitamin B3', ['Niacin', 'Nicotinsäure'], 'vitamine', None, 'C1=CC(=CN=C1)C(=O)O', 'Baustein von NAD.'),
 ('vitamin-b5', 'Vitamin B5', ['Pantothensäure'], 'vitamine', 988, 'CC(C)(CO)[C@@H](O)C(=O)NCCC(=O)O', 'Baustein von Coenzym A.'),
 ('vitamin-b6', 'Vitamin B6', ['Pyridoxin'], 'vitamine', 1054, 'CC1=NC=C(C(=C1O)CO)CO', 'Wichtig für den Umbau der Aminosäuren.'),
 ('biotin', 'Biotin', ['Vitamin B7'], 'vitamine', 171548, 'C1[C@H]2[C@@H]([C@@H](S1)CCCCC(=O)O)NC(=O)N2', 'Überträgt Kohlendioxid in Enzymen.'),
 ('folsaeure', 'Folsäure', ['Folat'], 'vitamine', None, 'Nc1nc2ncc(CNc3ccc(C(=O)N[C@@H](CCC(=O)O)C(=O)O)cc3)nc2c(=O)[nH]1', 'Nötig für neue DNA, besonders in der Schwangerschaft.'),
 ('vitamin-a', 'Vitamin A', ['Retinol'], 'vitamine', 445354, 'CC(=C/CO)\\C=C\\C=C(C)\\C=C\\C1=C(C)CCCC1(C)C', 'Wichtig für das Sehen, die Haut und das Wachstum.'),
 ('vitamin-d', 'Vitamin D3', ['Vitamin D', 'Cholecalciferol'], 'vitamine', 5280795, 'C[C@H](CCCC(C)C)[C@H]1CC[C@@H]\\2[C@@]1(CCC/C2=C\\C=C/3\\C[C@H](CCC3=C)O)C', 'Entsteht in der Haut durch Sonnenlicht, wichtig für die Knochen.'),
 ('vitamin-e', 'Vitamin E', ['α-Tocopherol'], 'vitamine', 14985, 'CC(C)CCC[C@@H](C)CCC[C@@H](C)CCC[C@]1(C)CCC2=C(C)C(O)=C(C)C(C)=C2O1', 'Schützt die Fette der Zellwände.'),
 ('vitamin-k', 'Vitamin K1', ['Vitamin K', 'Phyllochinon'], 'vitamine', 5284607, 'CC1=C(C(=O)C2=CC=CC=C2C1=O)C/C=C(\\C)/CCC[C@H](C)CCC[C@H](C)CCCC(C)C', 'Nötig für die Blutgerinnung.'),
 ('adp', 'Adenosindiphosphat', ['ADP'], 'vitamine', 6022, 'C1=NC2=C(C(=N1)N)N=CN2[C@H]3[C@@H]([C@@H]([C@H](O3)COP(=O)(O)OP(=O)(O)O)O)O', 'ATP mit einer Phosphatgruppe weniger.'),
 ('amp', 'Adenosinmonophosphat', ['AMP'], 'vitamine', 6083, 'C1=NC2=C(C(=N1)N)N=CN2[C@H]3[C@@H]([C@@H]([C@H](O3)COP(=O)(O)O)O)O', 'Mit nur einer Phosphatgruppe, ein Zeichen für Energiemangel.'),
 ('gtp', 'Guanosintriphosphat', ['GTP'], 'vitamine', None, 'C1=NC2=C(N1[C@H]3[C@@H]([C@@H]([C@H](O3)COP(=O)(O)OP(=O)(O)OP(=O)(O)O)O)O)NC(=NC2=O)N', 'Energieträger wie ATP, wichtig bei Signalen und beim Eiweißbau.'),
 ('nad', 'NAD+', ['Nicotinamid-adenin-dinukleotid'], 'vitamine', 925, 'NC(=O)c1ccc[n+](c1)[C@@H]1O[C@H](COP(=O)([O-])OP(=O)(O)OC[C@H]2O[C@@H](n3cnc4c(N)ncnc43)[C@H](O)[C@@H]2O)[C@@H](O)[C@H]1O', 'Nimmt beim Abbau von Nährstoffen Elektronen auf.'),
 ('nadh', 'NADH', [], 'vitamine', None, 'NC(=O)C1=CN(C=CC1)[C@@H]1O[C@H](COP(=O)(O)OP(=O)(O)OC[C@H]2O[C@@H](n3cnc4c(N)ncnc43)[C@H](O)[C@@H]2O)[C@@H](O)[C@H]1O', 'Beladenes NAD+, bringt Elektronen zur Atmungskette.'),
 ('nadph', 'NADPH', [], 'vitamine', None, 'NC(=O)C1=CN(C=CC1)[C@@H]1O[C@H](COP(=O)(O)OP(=O)(O)OC[C@H]2O[C@@H](n3cnc4c(N)ncnc43)[C@H](OP(=O)(O)O)[C@@H]2O)[C@@H](O)[C@H]1O', 'Liefert Elektronen zum Aufbau, etwa von Fettsäuren.'),
 ('fad', 'FAD', ['Flavin-adenin-dinukleotid'], 'vitamine', 643975, 'CC1=CC2=C(C=C1C)N(C[C@H](O)[C@H](O)[C@H](O)COP(O)(=O)OP(O)(=O)OC[C@H]3O[C@H]([C@H](O)[C@@H]3O)N4C=NC5=C4N=CN=C5N)C6=NC(=O)NC(=O)C6=N2', 'Elektronenüberträger aus Vitamin B2.'),
 ('coenzym-a', 'Coenzym A', [], 'vitamine', 87642, 'CC(C)(COP(=O)(O)OP(=O)(O)OC[C@@H]1[C@H]([C@H]([C@@H](O1)N2C=NC3=C(N=CN=C32)N)O)OP(=O)(O)O)[C@H](C(=O)NCCC(=O)NCCS)O', 'Träger für Fettsäuren und Essigsäurereste.'),
 ('glutathion', 'Glutathion', [], 'vitamine', 124886, 'C(CC(=O)N[C@@H](CS)C(=O)NCC(=O)O)[C@@H](C(=O)O)N', 'Schützt die Zelle vor aggressiven Sauerstoffformen.'),
 ('s-adenosylmethionin', 'S-Adenosylmethionin', ['SAM'], 'vitamine', 34755, 'C[S+](CC[C@@H](C(=O)[O-])N)C[C@@H]1[C@H]([C@H]([C@@H](O1)N2C=NC3=C2N=CN=C3N)O)O', 'Überträgt Methylgruppen.'),
 ('ubichinon', 'Ubichinon', ['Coenzym Q10'], 'vitamine', 5281915, 'CC1=C(C(=O)C(=C(C1=O)OC)OC)C/C=C(\\C)/CC/C=C(\\C)/CC/C=C(\\C)/CC/C=C(\\C)/CC/C=C(\\C)/CC/C=C(\\C)/CC/C=C(\\C)/CC/C=C(\\C)/CC/C=C(\\C)/CCC=C(C)C', 'Schwimmt in der Membran und transportiert Elektronen in der Atmungskette.'),
 ('camp', 'Zyklisches AMP', ['cAMP'], 'botenstoffe', 6076, 'C1[C@@H]2[C@H]([C@H]([C@@H](O2)N3C=NC4=C3N=CN=C4N)O)OP(=O)(O1)O', 'Botenstoff im Inneren der Zelle.'),
 ('noradrenalin', 'Noradrenalin', [], 'botenstoffe', 439260, 'NC[C@H](O)c1ccc(O)c(O)c1', 'Botenstoff für Wachheit und Blutdruck.'),
 ('melatonin', 'Melatonin', [], 'botenstoffe', 896, 'COc1ccc2[nH]cc(CCNC(C)=O)c2c1', 'Das Hormon der Nacht, macht müde.'),
 ('gaba', 'GABA', ['γ-Aminobuttersäure'], 'botenstoffe', None, 'C(CC(=O)O)CN', 'Wichtigster bremsender Botenstoff im Gehirn.'),
 ('histamin', 'Histamin', [], 'botenstoffe', 774, 'C1=C(NC=N1)CCN', 'Botenstoff bei Allergien und Entzündungen.'),
 ('cortisol', 'Cortisol', ['Kortisol'], 'botenstoffe', 5754, 'C[C@]12CCC(=O)C=C1CC[C@@H]3[C@@H]2[C@H](C[C@]4([C@H]3CC[C@@]4(C(=O)CO)O)C)O', 'Stresshormon, hebt den Blutzucker.'),
 ('thromboxan', 'Thromboxan', ['Thromboxan A2'], 'botenstoffe', 5280497, 'CCCCC[C@@H](/C=C/[C@@H]1[C@H]([C@@H]2C[C@@H](O2)O1)C/C=C\\CCCC(=O)O)O', 'Lässt Blutplättchen verklumpen.'),
 ('ameisensaeure', 'Ameisensäure', ['Methansäure'], 'alltag', None, 'OC=O', 'Brennt auf der Haut: Ameisen und Brennnesseln nutzen sie.'),
 ('oxalsaeure', 'Oxalsäure', [], 'alltag', None, 'OC(=O)C(=O)O', 'Steckt in Rhabarber und Spinat.'),
 ('weinsaeure', 'Weinsäure', [], 'alltag', None, 'OC(=O)[C@H](O)[C@@H](O)C(=O)O', 'Säure der Weintrauben, auch in Backpulver.'),
 ('isopropanol', 'Isopropanol', ['2-Propanol'], 'alltag', None, 'CC(C)O', 'Alkohol zum Desinfizieren und Reinigen.'),
 ('limonen', 'Limonen', [], 'alltag', None, 'CC(=C)[C@@H]1CCC(C)=CC1', 'Duft von Orangen- und Zitronenschalen.'),
 ('theobromin', 'Theobromin', [], 'alltag', None, 'Cn1cnc2c1c(=O)[nH]c(=O)n2C', 'Der anregende Stoff im Kakao, ein Verwandter des Koffeins.'),
 ('xylit', 'Xylit', ['Birkenzucker'], 'alltag', None, 'OC[C@H](O)[C@@H](O)[C@H](O)CO', 'Zuckeraustauschstoff, etwa in Kaugummi. Für Hunde giftig.'),
 ('sorbit', 'Sorbit', ['Sorbitol'], 'alltag', None, 'OC[C@H](O)[C@@H](O)[C@H](O)[C@H](O)CO', 'Zuckeraustauschstoff, kommt auch in Obst vor.'),
 ('aspartam', 'Aspartam', [], 'alltag', None, 'COC(=O)[C@H](Cc1ccccc1)NC(=O)[C@@H](N)CC(=O)O', 'Süßstoff, viel süßer als Zucker.'),
 ('saccharin', 'Saccharin', [], 'alltag', None, 'O=C1NS(=O)(=O)c2ccccc21', 'Der älteste künstliche Süßstoff.'),
 ('beta-carotin', 'Beta-Carotin', ['β-Carotin'], 'alltag', None, 'CC1=C(C(C)(C)CCC1)/C=C/C(C)=C/C=C/C(C)=C/C=C/C=C(C)/C=C/C=C(C)/C=C/C1=C(C)CCCC1(C)C', 'Macht Karotten orange. Der Körper baut daraus Vitamin A.'),
 ('toluol', 'Toluol', ['Methylbenzol'], 'brennstoffe', None, 'Cc1ccccc1', 'Lösungsmittel, auch in Benzin.'),
 ('cyclohexan', 'Cyclohexan', [], 'brennstoffe', None, 'C1CCCCC1', 'Ring aus sechs Kohlenstoffatomen, geknickt wie ein Sessel.'),
 ('schwefelwasserstoff', 'Schwefelwasserstoff', [], 'luft', None, 'S', 'Riecht nach faulen Eiern. Sehr giftig.'),
 ('schwefelsaeure', 'Schwefelsäure', [], 'alltag', None, 'OS(=O)(=O)O', 'Starke Säure, steckt in Autobatterien.'),
 ('salpetersaeure', 'Salpetersäure', [], 'alltag', None, 'O[N+](=O)[O-]', 'Starke Säure, Ausgangsstoff für Dünger.'),
 ('phosphorsaeure', 'Phosphorsäure', [], 'alltag', None, 'OP(=O)(O)O', 'Säuert Cola. Ihre Reste halten die DNA zusammen.'),
 ('kohlensaeure', 'Kohlensäure', [], 'alltag', None, 'OC(=O)O', 'Entsteht, wenn sich Kohlendioxid in Wasser löst.'),
 ('oelsaeure', 'Ölsäure', [], 'koerper', None, 'CCCCCCCC/C=C\\CCCCCCCC(=O)O', 'Häufige Fettsäure, etwa in Olivenöl.'),
 ('linolsaeure', 'Linolsäure', [], 'koerper', None, 'CCCCC/C=C\\C/C=C\\CCCCCCCC(=O)O', 'Lebensnotwendige Fettsäure aus Pflanzenölen.'),
 ('progesteron', 'Progesteron', [], 'botenstoffe', None, 'CC(=O)[C@H]1CC[C@H]2[C@@H]3CCC4=CC(=O)CC[C@]4(C)[C@H]3CC[C@]12C', 'Hormon, wichtig für die Schwangerschaft.'),
 ('acetylcholin', 'Acetylcholin', [], 'botenstoffe', None, 'CC(=O)OCC[N+](C)(C)C', 'Botenstoff, mit dem Nerven Muskeln ansteuern.'),
 ('l-dopa', 'L-DOPA', ['Levodopa'], 'botenstoffe', None, 'N[C@@H](Cc1ccc(O)c(O)c1)C(=O)O', 'Vorstufe von Dopamin, auch Arzneimittel bei Parkinson.'),
 ('hydroxytryptophan', '5-Hydroxytryptophan', ['5-HTP'], 'botenstoffe', None, 'N[C@@H](Cc1c[nH]c2ccc(O)cc12)C(=O)O', 'Vorstufe von Serotonin.'),
 ('cholin', 'Cholin', [], 'botenstoffe', None, 'C[N+](C)(C)CCO', 'Baustein von Acetylcholin und von Zellmembranen.'),
 ('homovanillinsaeure', 'Homovanillinsäure', [], 'stoffwechsel', None, 'COc1cc(CC(=O)O)ccc1O', 'Abbauprodukt von Dopamin.'),
 ('vanillinmandelsaeure', 'Vanillinmandelsäure', [], 'stoffwechsel', None, 'COc1cc(C(O)C(=O)O)ccc1O', 'Abbauprodukt von Adrenalin und Noradrenalin.'),
 ('hydroxyindolessigsaeure', '5-Hydroxyindolessigsäure', [], 'stoffwechsel', None, 'OC(=O)Cc1c[nH]c2ccc(O)cc12', 'Abbauprodukt von Serotonin.'),
 ('salicylsaeure', 'Salicylsäure', [], 'wirkstoffe', None, 'OC(=O)c1ccccc1O', 'Aus Weidenrinde. Vorläufer von Aspirin.'),
 ('morphin', 'Morphin', ['Morphium'], 'wirkstoffe', None, 'CN1CC[C@]23c4c5ccc(O)c4O[C@H]2[C@@H](O)C=C[C@H]3[C@H]1C5', 'Starkes Schmerzmittel aus dem Schlafmohn.'),
 ('codein', 'Codein', [], 'wirkstoffe', None, 'CN1CC[C@]23c4c5ccc(OC)c4O[C@H]2[C@@H](O)C=C[C@H]3[C@H]1C5', 'Hustenstiller, mit Morphin verwandt.'),
 ('amoxicillin', 'Amoxicillin', [], 'wirkstoffe', None, 'CC1(C)S[C@@H]2[C@H](NC(=O)[C@H](N)c3ccc(O)cc3)C(=O)N2[C@H]1C(=O)O', 'Häufig verschriebenes Antibiotikum aus der Penicillin-Familie.'),
 ('metformin', 'Metformin', [], 'wirkstoffe', None, 'CN(C)C(=N)NC(=N)N', 'Wichtigstes Tablettenmittel bei Typ-2-Diabetes.'),
 ('diclofenac', 'Diclofenac', [], 'wirkstoffe', None, 'OC(=O)Cc1ccccc1Nc1c(Cl)cccc1Cl', 'Gegen Schmerzen und Entzündungen.'),
 ('lidocain', 'Lidocain', [], 'wirkstoffe', None, 'CCN(CC)CC(=O)Nc1c(C)cccc1C', 'Örtliches Betäubungsmittel, etwa beim Zahnarzt.'),
 ('salbutamol', 'Salbutamol', [], 'wirkstoffe', None, 'CC(C)(C)NCC(O)c1ccc(O)c(CO)c1', 'Asthmaspray: weitet die Bronchien.'),
 ('chinin', 'Chinin', [], 'wirkstoffe', None, 'COc1ccc2nccc([C@H](O)[C@@H]3C[C@@H]4CCN3C[C@@H]4C=C)c2c1', 'Altes Malariamittel, macht Tonic Water bitter.'),
 ('atropin', 'Atropin', [], 'wirkstoffe', None, 'CN1[C@@H]2CC[C@H]1CC(OC(=O)C(CO)c1ccccc1)C2', 'Aus der Tollkirsche. Weitet die Pupillen.'),
]

NAMEN = {'H': 'Wasserstoff', 'C': 'Kohlenstoff', 'N': 'Stickstoff', 'O': 'Sauerstoff', 'S': 'Schwefel', 'P': 'Phosphor', 'Cl': 'Chlor', 'Na': 'Natrium', 'Fe': 'Eisen', 'Co': 'Kobalt'}
# Farben wie im Chemieunterricht (CPK); r = Kugel im Kugel-Stab-Bild, voll = Van-der-Waals-Radius, beides in Ångström
ELEMENTE = {'H': ('#f2f2f2', .25, 1.20), 'C': ('#555b66', .38, 1.70), 'N': ('#3d63dd', .37, 1.55), 'O': ('#e0412f', .36, 1.52),
            'S': ('#e3c21c', .45, 1.80), 'P': ('#f08a24', .45, 1.80), 'Cl': ('#45b34a', .45, 1.75), 'Na': ('#9a5fd0', .50, 1.60), 'Fe': ('#c96a2b', .55, 1.95), 'Co': ('#e0699a', .55, 1.95)}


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
    n = 1 if m.GetNumAtoms() < 4 else 60 if m.GetNumAtoms() < 90 else 8   # große Moleküle: weniger Versuche
    if m.GetNumAtoms() >= 90: p.useRandomCoords = True
    ids = list(AllChem.EmbedMultipleConfs(m, n, p))
    assert ids, kennung
    if AllChem.MMFFHasAllMoleculeParams(m): r = AllChem.MMFFOptimizeMoleculeConfs(m, maxIters=2000)
    else: r = AllChem.UFFOptimizeMoleculeConfs(m, maxIters=2000)
    beste = min(range(len(ids)), key=lambda i: r[i][1])
    lage = m.GetConformer(ids[beste]).GetPositions()
    Chem.Kekulize(m, clearAromaticFlags=True)
    atome = [a.GetSymbol() for a in m.GetAtoms()]
    bind = [[b.GetBeginAtomIdx(), b.GetEndAtomIdx(), int(b.GetBondTypeAsDouble())] for b in m.GetBonds()]
    if kennung == 'haem':   # gerechnet wird der Ring ohne Metall; dann ersetzt Eisen die zwei Wasserstoffe in der Mitte
        ns = [i for i, e in enumerate(atome) if e == 'N']
        weg = {j for a, b, _ in bind for i, j in ((a, b), (b, a)) if i in ns and atome[j] == 'H'}
        assert len(ns) == 4 and len(weg) == 2
        bleibt = [i for i in range(len(atome)) if i not in weg]
        neu = {i: n for n, i in enumerate(bleibt)}
        mitte = lage[ns].mean(0)
        atome = [atome[i] for i in bleibt] + ['Fe']
        bind = [[neu[a], neu[b], o] for a, b, o in bind if a in neu and b in neu] + [[neu[i], len(bleibt), 1] for i in ns]
        lage = [lage[i] for i in bleibt] + [mitte]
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
    if art == 'buckminsterfulleren':   # abgestumpftes Ikosaeder; die 30 Kanten zwischen zwei Sechsecken sind Doppelbindungen
        g = (1 + 5 ** .5) / 2
        punkte = set()
        for x, y, z in [(0, 1, 3 * g), (1, 2 + g, 2 * g), (g, 2, 2 * g + 1)]:
            for v in [(sx * x, sy * y, sz * z) for sx in (1, -1) for sy in (1, -1) for sz in (1, -1)]:
                for k in range(3): punkte.add(tuple(round(c, 6) + 0.0 for c in v[k:] + v[:k]))
        roh = sorted(punkte)
        paare = [(i, j) for i in range(60) for j in range(i + 1, 60) if abs(math.dist(roh[i], roh[j]) - 2) < .01]
        nachbarn = [{j for p in paare for j in p if i in p and j != i} for i in range(60)]
        def im_fuenfring(i, j):
            return any(nachbarn[c] & nachbarn[d] for c in nachbarn[i] - {j} for d in nachbarn[j] - {i})
        assert len(roh) == 60 and len(paare) == 90
        bind = [[i, j, 1 if im_fuenfring(i, j) else 2] for i, j in paare]
        assert sum(o == 2 for _, _, o in bind) == 30
        return ['C'] * 60, [tuple(c * .71 for c in q) for q in roh], bind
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


# Zu verwickelt zum Selberrechnen: fertige Form aus der Ligandensammlung der Protein Data Bank (CC0),
# https://files.rcsb.org/ligands/download/<Code>_ideal.sdf, abgelegt in build/vorlagen/
VORLAGEN = [
 ('vitamin-b12', 'Vitamin B12', ['Cobalamin', 'Cyanocobalamin'], 'vitamine', 'CNC', 'Das größte Vitamin, mit einem Kobaltatom in der Mitte. Nötig für Blutbildung und Nerven.'),
]


def vorlage(code):
    z = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vorlagen', code + '.sdf')).read().split('\n')
    na, nb = int(z[3][:3]), int(z[3][3:6])
    atome = [l[31:34].strip().capitalize() for l in z[4:4 + na]]
    lage = [[float(l[i:i + 10]) for i in (0, 10, 20)] for l in z[4:4 + na]]
    bind = [[int(l[:3]) - 1, int(l[3:6]) - 1, int(l[6:9])] for l in z[4 + na:4 + na + nb]]
    # Die Sammlung setzt manchmal einen Wasserstoff auf ein geladenes Sauerstoffatom, viel zu nah: weg damit
    weg = {h for a, b, _ in bind for h in (a, b) if atome[h] == 'H' and math.dist(lage[a], lage[b]) < .6}
    neu = {i: n for n, i in enumerate(i for i in range(na) if i not in weg)}
    return [atome[i] for i in neu], [lage[i] for i in neu], [[neu[a], neu[b], o] for a, b, o in bind if a in neu and b in neu]


KRISTALLE = [
 ('kochsalz', 'Kochsalz', ['Natriumchlorid', 'Salz'], None, 'NaCl', 'Ein Ausschnitt aus dem Kristall: Natrium und Chlor wechseln sich ab. Die Stäbe zeigen nur, wer neben wem sitzt.'),
 ('diamant', 'Diamant', [], None, 'C', 'Jedes Kohlenstoffatom hält vier Nachbarn. Darum ist Diamant so hart. Ein kleiner Ausschnitt.'),
 ('graphit', 'Graphit', [], None, 'C', 'Schichten aus Sechsecken, die leicht übereinander gleiten. Darum schreibt ein Bleistift. Ein kleiner Ausschnitt.'),
 ('buckminsterfulleren', 'Fußballmolekül', ['Buckminsterfulleren', 'C60'], None, 'C₆₀', '60 Kohlenstoffatome in Fünfecken und Sechsecken, wie die Flicken eines Fußballs.'),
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
    for kennung, name, auch, gruppe, code, text in VORLAGEN:
        atome, lage, bind = vorlage(code)
        liste.append(eintrag(kennung, name, auch, gruppe, None, text, atome, lage, bind, formel(atome)))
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

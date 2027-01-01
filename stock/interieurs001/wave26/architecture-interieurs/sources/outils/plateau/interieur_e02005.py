"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02005'
SCENE='E02005'
ROW={'origin': 'E02005', 'entrance_id': '102005', 'model': 'Cite7', 'sx': '1.245000036', 'sy': '1.013613343', 'sz': '0.957758623', 'shell_width': '20.716800596', 'shell_depth': '9.807448302', 'ground_storey_height': '3.639885516', 'upper_storey_height': '3.152337497', 'storeys': '3', 'door_width': '2.813700081', 'door_height': '2.779327787', 'door_local_x': '0.000000000', 'threshold_x': '2895.889923019', 'threshold_z': '1760.261153259', 'outward_x': '0.095845750', 'outward_z': '0.995396199'}
PROFILE=['Cercle des carnets de petits croquis', 'Cercle des carnets de petits croquis', 'occupants partagent graphique et lettres', 'carnets_de_petits_croquis', 'graphique', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:slate:writingcase']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

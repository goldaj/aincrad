"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03936'
SCENE='E03936'
ROW={'origin': 'E03936', 'entrance_id': '103936', 'model': 'Cite2', 'sx': '1.293333300', 'sy': '0.978237212', 'sz': '0.973275870', 'shell_width': '21.521066119', 'shell_depth': '9.966344908', 'ground_storey_height': '3.943274200', 'upper_storey_height': '3.042317728', 'storeys': '2', 'door_width': '2.922933259', 'door_height': '2.682326434', 'door_local_x': '0.000000000', 'threshold_x': '2557.071120300', 'threshold_z': '2135.470212708', 'outward_x': '-0.601815041', 'outward_z': '-0.798635497'}
PROFILE=['Cercle des dessinateurs de jardins', 'Cercle des dessinateurs de jardins', 'occupants partagent herbier et graphique', 'cercle_des_dessinateurs_de_jardins', 'herbier', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'steppedbench:planter:ledgeropen']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

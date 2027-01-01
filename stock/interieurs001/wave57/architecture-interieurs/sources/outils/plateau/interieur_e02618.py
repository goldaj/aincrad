"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02618'
SCENE='E02618'
ROW={'origin': 'E02618', 'entrance_id': '102618', 'model': 'Cite5', 'sx': '1.251666609', 'sy': '1.111111164', 'sz': '0.920689636', 'shell_width': '20.827732378', 'shell_depth': '9.427861873', 'ground_storey_height': '4.152222420', 'upper_storey_height': '3.455555720', 'storeys': '3', 'door_width': '2.828766537', 'door_height': '3.046666812', 'door_local_x': '0.000000000', 'threshold_x': '1771.971035614', 'threshold_z': '1865.269296875', 'outward_x': '-0.441035994', 'outward_z': '-0.897489416'}
PROFILE=['Atelier des mesures de tables de repas', 'Atelier des mesures de tables de repas', 'occupants partagent formes et lettres', 'atelier_des_mesures_de_tables_de_repas', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:measure:breadboard']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03051'
SCENE='E03051'
ROW={'origin': 'E03051', 'entrance_id': '103051', 'model': 'Cite8', 'sx': '1.298333355', 'sy': '1.085719585', 'sz': '0.867241358', 'shell_width': '21.604267035', 'shell_depth': '8.880551510', 'ground_storey_height': '4.157220293', 'upper_storey_height': '3.376587911', 'storeys': '2', 'door_width': '2.934233383', 'door_height': '2.977043103', 'door_local_x': '0.000000000', 'threshold_x': '3143.665205383', 'threshold_z': '1955.229222412', 'outward_x': '-0.597904985', 'outward_z': '0.801566983'}
PROFILE=['Atelier des échantillons de tapisserie', 'Atelier des échantillons de tapisserie', 'occupants partagent graphique et formes', 'atelier_des_échantillons_de_tapisserie', 'graphique', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:weavepanel:shuttle']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

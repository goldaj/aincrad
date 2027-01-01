"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02186'
SCENE='E02186'
ROW={'origin': 'E02186', 'entrance_id': '102186', 'model': 'Cite9', 'sx': '1.015555553', 'sy': '1.028147697', 'sz': '0.843103449', 'shell_width': '16.898844399', 'shell_depth': '8.633379317', 'ground_storey_height': '3.842187945', 'upper_storey_height': '3.197539339', 'storeys': '3', 'door_width': '2.295155549', 'door_height': '2.819180986', 'door_local_x': '0.000000000', 'threshold_x': '2257.831095428', 'threshold_z': '1785.427544250', 'outward_x': '0.498336418', 'outward_z': '-0.866983745'}
PROFILE=["Atelier des plaques d'inventaire", "Atelier des plaques d'inventaire", 'occupants partagent graphique et lettres', "atelier_des_plaques_d'inventaire", 'graphique', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:slate:memorybox']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

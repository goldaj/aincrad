"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00787'
SCENE='E00787'
ROW={'origin': 'E00787', 'entrance_id': '100787', 'model': 'Cite5', 'sx': '0.907222246', 'sy': '0.967668533', 'sz': '0.950862085', 'shell_width': '15.096178166', 'shell_depth': '9.736827753', 'ground_storey_height': '3.616177309', 'upper_storey_height': '3.009449139', 'storeys': '3', 'door_width': '2.050322275', 'door_height': '2.653347118', 'door_local_x': '0.000000000', 'threshold_x': '2178.277633820', 'threshold_z': '1474.468182678', 'outward_x': '-0.082634267', 'outward_z': '-0.996579941'}
PROFILE=['Maison des évaluateurs de boîtes à souvenirs', 'Maison des évaluateurs de boîtes à souvenirs', 'occupants partagent formes et lettres', 'maison_des_évaluateurs_de_boîtes_à_souvenirs', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:memorybox:scale']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

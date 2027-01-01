"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01029'
SCENE='E01029'
ROW={'origin': 'E01029', 'entrance_id': '101029', 'model': 'Cite5', 'sx': '1.318333315', 'sy': '1.037024498', 'sz': '1.106034463', 'shell_width': '21.937066364', 'shell_depth': '11.325792906', 'ground_storey_height': '3.875360549', 'upper_storey_height': '3.225146189', 'storeys': '3', 'door_width': '2.979433292', 'door_height': '2.843521173', 'door_local_x': '0.000000000', 'threshold_x': '2906.634137726', 'threshold_z': '1546.312961426', 'outward_x': '0.256795463', 'outward_z': '0.966465773'}
PROFILE=['Maison des sonneurs des heures de voyage', 'Maison des sonneurs des heures de voyage', 'occupants partagent formes et carte', 'maison_des_sonneurs_des_heures_de_voyage', 'formes', 'effets', 'carte', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:bell:routeboard']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

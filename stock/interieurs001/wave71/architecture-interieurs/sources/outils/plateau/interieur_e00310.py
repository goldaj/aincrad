"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00310'
SCENE='E00310'
ROW={'origin': 'E00310', 'entrance_id': '100310', 'model': 'Cite3', 'sx': '1.219999976', 'sy': '1.151902199', 'sz': '1.073275880', 'shell_width': '20.300799600', 'shell_depth': '10.990345011', 'ground_storey_height': '4.136480796', 'upper_storey_height': '3.582415838', 'storeys': '3', 'door_width': '2.757199946', 'door_height': '3.158515829', 'door_local_x': '0.000000000', 'threshold_x': '3352.183438263', 'threshold_z': '1327.579248047', 'outward_x': '0.328207267', 'outward_z': '-0.944605733'}
PROFILE=['Atelier des toupies en bois de petits jardins', 'Atelier des toupies en bois de petits jardins', 'occupants partagent formes et herbier', 'atelier_des_toupies_en_bois_de_petits_jardins', 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:top:rake']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

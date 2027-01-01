"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04268'
SCENE='E04268'
ROW={'origin': 'E04268', 'entrance_id': '104268', 'model': 'Cite7', 'sx': '1.209444435', 'sy': '1.030835748', 'sz': '0.932758642', 'shell_width': '20.125155403', 'shell_depth': '9.551448499', 'ground_storey_height': '3.701731170', 'upper_storey_height': '3.205899175', 'storeys': '3', 'door_width': '2.733344424', 'door_height': '2.826551620', 'door_local_x': '0.000000000', 'threshold_x': '3361.695204163', 'threshold_z': '2191.276681519', 'outward_x': '0.258650456', 'outward_z': '-0.965970984'}
PROFILE=['Maison des peignes et navettes de la réserve', 'Maison des peignes et navettes de la réserve', 'occupants partagent formes et effets', 'maison_des_peignes_et_navettes_de_la_réserve', 'formes', 'effets', 'effets', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:comb:rack']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

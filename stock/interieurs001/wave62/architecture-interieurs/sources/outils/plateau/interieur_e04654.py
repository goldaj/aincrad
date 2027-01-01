"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04654'
SCENE='E04654'
ROW={'origin': 'E04654', 'entrance_id': '104654', 'model': 'Cite8', 'sx': '1.245555574', 'sy': '1.087493777', 'sz': '0.861206876', 'shell_width': '20.726044758', 'shell_depth': '8.818758412', 'ground_storey_height': '4.164013673', 'upper_storey_height': '3.382105647', 'storeys': '2', 'door_width': '2.814955598', 'door_height': '2.981907937', 'door_local_x': '0.000000000', 'threshold_x': '4780.440457001', 'threshold_z': '2263.071836853', 'outward_x': '0.510392832', 'outward_z': '0.859941368'}
PROFILE=['Maison des nettoyeurs de coffres de fête de jardin', 'Maison des nettoyeurs de coffres de fête de jardin', 'occupants partagent formes et herbier', 'maison_des_nettoyeurs_de_coffres_de_fête_de_jardin', 'formes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:duster:planter']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00870'
SCENE='E00870'
ROW={'origin': 'E00870', 'entrance_id': '100870', 'model': 'Cite7', 'sx': '1.372222171', 'sy': '0.980207205', 'sz': '1.042241359', 'shell_width': '22.833776924', 'shell_depth': '10.672551515', 'ground_storey_height': '3.519924073', 'upper_storey_height': '3.048444407', 'storeys': '3', 'door_width': '3.101222106', 'door_height': '2.687728156', 'door_local_x': '0.000000000', 'threshold_x': '3994.537118530', 'threshold_z': '1504.756961670', 'outward_x': '-0.523391171', 'outward_z': '0.852092532'}
PROFILE=['Atelier des cordons de manche', 'Atelier des cordons de manche', 'occupants partagent formes et graphique', 'atelier_des_cordons_de_manche', 'formes', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:braidframe:comb']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

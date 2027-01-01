"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01610'
SCENE='E01610'
ROW={'origin': 'E01610', 'entrance_id': '101610', 'model': 'Cite7', 'sx': '1.248333366', 'sy': '1.129197955', 'sz': '1.173275820', 'shell_width': '20.772267210', 'shell_depth': '12.014344394', 'ground_storey_height': '4.054949857', 'upper_storey_height': '3.511805640', 'storeys': '3', 'door_width': '2.821233407', 'door_height': '3.096260793', 'door_local_x': '0.000000000', 'threshold_x': '2952.419058228', 'threshold_z': '1682.086760864', 'outward_x': '-0.477925468', 'outward_z': '0.878400391'}
PROFILE=['Cercle des plans de passerelles', 'Cercle des plans de passerelles', 'occupants partagent maquette et plans', 'cercle_des_plans_de_passerelles', 'maquette', 'effets', 'plans', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:bridge:measure']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

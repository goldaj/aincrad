"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03716'
SCENE='E03716'
ROW={'origin': 'E03716', 'entrance_id': '103716', 'model': 'Cite1', 'sx': '1.078888869', 'sy': '1.004984498', 'sz': '0.821551735', 'shell_width': '17.952710784', 'shell_depth': '8.412689763', 'ground_storey_height': '3.755627069', 'upper_storey_height': '3.125501789', 'storeys': '3', 'door_width': '2.438288844', 'door_height': '2.755667494', 'door_local_x': '0.000000000', 'threshold_x': '2406.822633362', 'threshold_z': '2091.961908264', 'outward_x': '0.635404609', 'outward_z': '-0.772179372'}
PROFILE=['Maison des navettes de petits jeux de guilde', 'Maison des navettes de petits jeux de guilde', 'occupants partagent formes et jetons', 'maison_des_navettes_de_petits_jeux_de_guilde', 'formes', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:shuttle:gameboard']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

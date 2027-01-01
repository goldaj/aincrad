"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04239'
SCENE='E04239'
ROW={'origin': 'E04239', 'entrance_id': '104239', 'model': 'Cite11', 'sx': '0.812777786', 'sy': '1.083477974', 'sz': '1.005172393', 'shell_width': '13.524622357', 'shell_depth': '10.292965302', 'ground_storey_height': '3.890769404', 'upper_storey_height': '3.369616499', 'storeys': '3', 'door_width': '1.836877796', 'door_height': '2.970896605', 'door_local_x': '0.000000000', 'threshold_x': '1780.091167450', 'threshold_z': '2195.202350464', 'outward_x': '0.369422386', 'outward_z': '0.929261589'}
PROFILE=['Atelier des clochettes tissées de portes', 'Atelier des clochettes tissées de portes', 'occupants partagent formes et effets', 'atelier_des_clochettes_tissées_de_portes', 'formes', 'effets', 'effets', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:bell:weavepanel']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

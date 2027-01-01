"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04716'
SCENE='E04716'
ROW={'origin': 'E04716', 'entrance_id': '104716', 'model': 'Cite7', 'sx': '0.706111093', 'sy': '0.997678101', 'sz': '1.036206885', 'shell_width': '11.749688588', 'shell_depth': '10.610758507', 'ground_storey_height': '3.582662061', 'upper_storey_height': '3.102778894', 'storeys': '3', 'door_width': '1.595811070', 'door_height': '2.735633353', 'door_local_x': '0.000000000', 'threshold_x': '1444.961167603', 'threshold_z': '2273.488068237', 'outward_x': '-0.384295353', 'outward_z': '0.923210204'}
PROFILE=['Cercle des dessins de ponts piétons', 'Cercle des dessins de ponts piétons', 'occupants partagent maquette et plans', 'dessins_de_ponts_piétons', 'maquette', 'effets', 'plans', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:bridge:measure']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

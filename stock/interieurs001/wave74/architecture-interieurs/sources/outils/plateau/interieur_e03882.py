"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03882'
SCENE='E03882'
ROW={'origin': 'E03882', 'entrance_id': '103882', 'model': 'Cite7', 'sx': '0.860555575', 'sy': '1.058998227', 'sz': '0.931034499', 'shell_width': '14.319644769', 'shell_depth': '9.533793265', 'ground_storey_height': '3.802862634', 'upper_storey_height': '3.293484486', 'storeys': '3', 'door_width': '1.944855600', 'door_height': '2.903773139', 'door_local_x': '0.000000000', 'threshold_x': '3946.808907928', 'threshold_z': '2122.571643372', 'outward_x': '0.318628450', 'outward_z': '-0.947879692'}
PROFILE=['Maison des navettes à lumière de chandelle', 'Maison des navettes à lumière de chandelle', 'occupants partagent formes et effets', 'maison_des_navettes_à_lumière_de_chandelle', 'formes', 'effets', 'effets', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:shuttle:candlestand']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

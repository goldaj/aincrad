"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04735'
SCENE='E04735'
ROW={'origin': 'E04735', 'entrance_id': '104735', 'model': 'Cite5', 'sx': '0.751111103', 'sy': '1.059413910', 'sz': '0.891379309', 'shell_width': '12.498488756', 'shell_depth': '9.127724126', 'ground_storey_height': '3.959029781', 'upper_storey_height': '3.294777260', 'storeys': '3', 'door_width': '1.697511093', 'door_height': '2.904912941', 'door_local_x': '0.000000000', 'threshold_x': '4145.829810181', 'threshold_z': '2267.585172729', 'outward_x': '0.284851969', 'outward_z': '-0.958571518'}
PROFILE=['Maison des chandeliers des réserves de graines', 'Maison des chandeliers des réserves de graines', 'occupants partagent effets et herbier', 'maison_des_chandeliers_des_réserves_de_graines', 'effets', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:candlestand:seedbox']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

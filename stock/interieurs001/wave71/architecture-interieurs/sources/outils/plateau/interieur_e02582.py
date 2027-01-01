"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02582'
SCENE='E02582'
ROW={'origin': 'E02582', 'entrance_id': '102582', 'model': 'Cite11', 'sx': '0.907777772', 'sy': '1.101042867', 'sz': '0.960344816', 'shell_width': '15.105422119', 'shell_depth': '9.833930912', 'ground_storey_height': '3.953844934', 'upper_storey_height': '3.424243315', 'storeys': '3', 'door_width': '2.051577764', 'door_height': '3.019059541', 'door_local_x': '0.000000000', 'threshold_x': '2378.934789734', 'threshold_z': '1867.385914612', 'outward_x': '-0.497276827', 'outward_z': '0.867591930'}
PROFILE=['Remise des époussettes de tables de jeu', 'Remise des époussettes de tables de jeu', 'occupants partagent effets et jetons', 'remise_des_époussettes_de_tables_de_jeu', 'effets', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:duster:gameboard']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02918'
SCENE='E02918'
ROW={'origin': 'E02918', 'entrance_id': '102918', 'model': 'Cite4', 'sx': '1.081666670', 'sy': '0.985872865', 'sz': '1.248275880', 'shell_width': '17.998933393', 'shell_depth': '12.782345011', 'ground_storey_height': '3.774907199', 'upper_storey_height': '3.066064609', 'storeys': '2', 'door_width': '2.444566675', 'door_height': '2.703263395', 'door_local_x': '0.000000000', 'threshold_x': '2413.060093384', 'threshold_z': '1919.737348633', 'outward_x': '0.536710656', 'outward_z': '-0.843766361'}
PROFILE=['Foyer des messagers de ponts de jardin', 'Foyer des messagers de ponts de jardin', 'occupants partagent carte et formes', 'foyer_des_messagers_de_ponts_de_jardin', 'carte', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:bridge:bottle']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

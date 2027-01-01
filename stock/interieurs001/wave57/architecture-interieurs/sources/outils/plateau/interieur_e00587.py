"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00587'
SCENE='E00587'
ROW={'origin': 'E00587', 'entrance_id': '100587', 'model': 'Cite8', 'sx': '0.950000014', 'sy': '1.041469455', 'sz': '1.032758625', 'shell_width': '15.808000240', 'shell_depth': '10.575448318', 'ground_storey_height': '3.987786542', 'upper_storey_height': '3.238970004', 'storeys': '2', 'door_width': '2.147000033', 'door_height': '2.855709245', 'door_local_x': '0.000000000', 'threshold_x': '1772.212211609', 'threshold_z': '1423.661935425', 'outward_x': '0.573433441', 'outward_z': '0.819252152'}
PROFILE=['Salle des jeux à jetons de faïence', 'Salle des jeux à jetons de faïence', 'occupants partagent jetons et graphique', 'salle_des_jeux_à_jetons_de_faïence', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'steppedbench:gameboard:tilemodel']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

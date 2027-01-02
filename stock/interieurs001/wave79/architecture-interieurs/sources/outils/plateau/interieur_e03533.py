"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03533'
SCENE='E03533'
ROW={'origin': 'E03533', 'entrance_id': '103533', 'model': 'Cite9', 'sx': '1.150555551', 'sy': '1.018487453', 'sz': '1.156034483', 'shell_width': '19.145244365', 'shell_depth': '11.837793108', 'ground_storey_height': '3.806087614', 'upper_storey_height': '3.167495980', 'storeys': '3', 'door_width': '2.600255545', 'door_height': '2.792692597', 'door_local_x': '0.000000000', 'threshold_x': '4450.641647797', 'threshold_z': '2055.518014526', 'outward_x': '-0.410241397', 'outward_z': '0.911976971'}
PROFILE=['Salle des parties de jeux sur tapis orné', 'Salle des parties de jeux sur tapis orné', 'occupants partagent jetons et formes', 'salle_des_parties_de_jeux_sur_tapis_orné', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:gameboard:weavepanel']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

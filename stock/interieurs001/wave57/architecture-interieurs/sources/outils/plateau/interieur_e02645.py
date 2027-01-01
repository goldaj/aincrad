"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02645'
SCENE='E02645'
ROW={'origin': 'E02645', 'entrance_id': '102645', 'model': 'Cite3', 'sx': '1.004444445', 'sy': '1.136577010', 'sz': '1.199137926', 'shell_width': '16.713955563', 'shell_depth': '12.279172365', 'ground_storey_height': '4.081448043', 'upper_storey_height': '3.534754502', 'storeys': '3', 'door_width': '2.270044445', 'door_height': '3.116494162', 'door_local_x': '0.000000000', 'threshold_x': '2229.623553162', 'threshold_z': '1869.925097046', 'outward_x': '0.500604464', 'outward_z': '-0.865676135'}
PROFILE=['Cercle des joueurs de plateau en terrasse', 'Cercle des joueurs de plateau en terrasse', 'occupants partagent jetons et formes', 'cercle_des_joueurs_de_plateau_en_terrasse', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:gameboard:measure']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

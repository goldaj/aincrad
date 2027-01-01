"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02820'
SCENE='E02820'
ROW={'origin': 'E02820', 'entrance_id': '102820', 'model': 'Cite8', 'sx': '0.896666679', 'sy': '1.019289851', 'sz': '1.042241371', 'shell_width': '14.920533538', 'shell_depth': '10.672551644', 'ground_storey_height': '3.902860840', 'upper_storey_height': '3.169991437', 'storeys': '2', 'door_width': '2.026466695', 'door_height': '2.794892772', 'door_local_x': '0.000000000', 'threshold_x': '1853.067579041', 'threshold_z': '1909.983788147', 'outward_x': '-0.620737342', 'outward_z': '0.784018592'}
PROFILE=['Cercle des joueurs de plateau en famille', 'Cercle des joueurs de plateau en famille', 'occupants partagent jetons et formes', 'cercle_des_joueurs_de_plateau_en_famille', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:gameboard:measure']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

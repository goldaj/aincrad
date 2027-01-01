"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04533'
SCENE='E04533'
ROW={'origin': 'E04533', 'entrance_id': '104533', 'model': 'Cite10', 'sx': '1.099444454', 'sy': '0.971250713', 'sz': '1.125862101', 'shell_width': '18.294755708', 'shell_depth': '11.528827916', 'ground_storey_height': '3.915111624', 'upper_storey_height': '3.020589717', 'storeys': '2', 'door_width': '2.484744465', 'door_height': '2.663169455', 'door_local_x': '0.000000000', 'threshold_x': '2443.426706543', 'threshold_z': '2244.806947021', 'outward_x': '-0.586937751', 'outward_z': '0.809632063'}
PROFILE=['Maison des soigneurs de livres', 'Maison des soigneurs de livres', 'occupants partagent lettres et formes', 'maison_des_soigneurs_de_livres', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:duster:bookrest']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

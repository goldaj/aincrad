"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03382'
SCENE='E03382'
ROW={'origin': 'E03382', 'entrance_id': '103382', 'model': 'Cite1', 'sx': '1.242222231', 'sy': '1.116469026', 'sz': '1.246551720', 'shell_width': '20.670577923', 'shell_depth': '12.764689608', 'ground_storey_height': '4.172244749', 'upper_storey_height': '3.472218670', 'storeys': '3', 'door_width': '2.807422242', 'door_height': '3.061358068', 'door_local_x': '0.000000000', 'threshold_x': '2426.282423706', 'threshold_z': '2021.649169617', 'outward_x': '0.642787595', 'outward_z': '0.766044455'}
PROFILE=['Maison des petits jeux de bois', 'Maison des petits jeux de bois', 'familles fabriquent petits jouets sans pari', 'petits_jeux_bois', 'jetons', 'effets', 'pions', '63503c', 'a48764', '6d795e', 'e5dcc9', '504033', 'pairedplinth:gameboard:top']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

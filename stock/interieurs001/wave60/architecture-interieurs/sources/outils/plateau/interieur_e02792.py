"""Original non-canonical reserved interior wave60; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02792'
SCENE='E02792'
ROW={'origin': 'E02792', 'entrance_id': '102792', 'model': 'Cite8', 'sx': '0.740000002', 'sy': '0.991558969', 'sz': '0.854310345', 'shell_width': '12.313600034', 'shell_depth': '8.748137930', 'ground_storey_height': '3.796679292', 'upper_storey_height': '3.083748394', 'storeys': '2', 'door_width': '1.672400005', 'door_height': '2.718854693', 'door_local_x': '0.000000000', 'threshold_x': '3649.223777313', 'threshold_z': '1896.498514099', 'outward_x': '0.371205765', 'outward_z': '-0.928550634'}
PROFILE=['Maison des conservateurs de fioles de salle de jeu', 'Maison des conservateurs de fioles de salle de jeu', 'occupants partagent formes et jetons', 'maison_des_conservateurs_de_fioles_de_salle_de_jeu', 'formes', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:bottle:gameboard']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

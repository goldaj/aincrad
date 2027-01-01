"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03350'
SCENE='E03350'
ROW={'origin': 'E03350', 'entrance_id': '103350', 'model': 'Cite8', 'sx': '1.146666631', 'sy': '0.975122273', 'sz': '0.995689649', 'shell_width': '19.080532744', 'shell_depth': '10.195862006', 'ground_storey_height': '3.733743183', 'upper_storey_height': '3.032630269', 'storeys': '2', 'door_width': '2.591466587', 'door_height': '2.673785272', 'door_local_x': '0.000000000', 'threshold_x': '2966.411885529', 'threshold_z': '2016.115811157', 'outward_x': '0.112162694', 'outward_z': '0.993689856'}
PROFILE=['Salle des jeux de logique dessinée', 'Salle des jeux de logique dessinée', 'occupants partagent jetons et graphique', 'jeux_de_logique_dessinée', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'desk:gameboard:slate']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

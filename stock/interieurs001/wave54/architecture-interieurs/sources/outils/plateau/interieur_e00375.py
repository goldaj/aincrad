"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00375'
SCENE='E00375'
ROW={'origin': 'E00375', 'entrance_id': '100375', 'model': 'Cite10', 'sx': '0.836666663', 'sy': '0.956862092', 'sz': '0.971551739', 'shell_width': '13.922133270', 'shell_depth': '9.948689808', 'ground_storey_height': '3.857111093', 'upper_storey_height': '2.975841106', 'storeys': '2', 'door_width': '1.890866658', 'door_height': '2.623715856', 'door_local_x': '0.000000000', 'threshold_x': '3093.668762207', 'threshold_z': '1350.907940979', 'outward_x': '-0.599303096', 'outward_z': '-0.800522204'}
PROFILE=['Salle des jeux à jetons gravés', 'Salle des jeux à jetons gravés', 'occupants partagent jetons et graphique', 'salle_des_jeux_à_jetons_gravés', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:gameboard:tilemodel']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

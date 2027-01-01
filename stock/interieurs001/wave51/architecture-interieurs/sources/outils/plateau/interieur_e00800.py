"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00800'
SCENE='E00800'
ROW={'origin': 'E00800', 'entrance_id': '100800', 'model': 'Cite5', 'sx': '1.138333286', 'sy': '1.061702847', 'sz': '1.014655171', 'shell_width': '18.941865876', 'shell_depth': '10.390068948', 'ground_storey_height': '3.967583541', 'upper_storey_height': '3.301895856', 'storeys': '3', 'door_width': '2.572633226', 'door_height': '2.911189208', 'door_local_x': '0.000000000', 'threshold_x': '2158.193491135', 'threshold_z': '1486.929906616', 'outward_x': '0.131564360', 'outward_z': '0.991307631'}
PROFILE=['Salle de jeux des guetteurs', 'Salle de jeux des guetteurs', 'occupants partagent jetons et formes', 'salle_de_jeux_des_guetteurs', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:gameboard:bell']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

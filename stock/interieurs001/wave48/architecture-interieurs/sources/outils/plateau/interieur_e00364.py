"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00364'
SCENE='E00364'
ROW={'origin': 'E00364', 'entrance_id': '100364', 'model': 'Cite11', 'sx': '0.821666671', 'sy': '1.057798386', 'sz': '1.254310310', 'shell_width': '13.672533410', 'shell_depth': '12.844137576', 'ground_storey_height': '3.798554003', 'upper_storey_height': '3.289752979', 'storeys': '3', 'door_width': '1.856966677', 'door_height': '2.900483173', 'door_local_x': '0.000000000', 'threshold_x': '2441.857856140', 'threshold_z': '1346.127421875', 'outward_x': '0.510392817', 'outward_z': '-0.859941377'}
PROFILE=['Atelier des tuiles des lettrés', 'Atelier des tuiles des lettrés', 'occupants partagent graphique et lettres', 'atelier_des_tuiles_des_lettrés', 'graphique', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:tilemodel:bookrest']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

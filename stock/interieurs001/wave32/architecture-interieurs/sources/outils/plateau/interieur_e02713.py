"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02713'
SCENE='E02713'
ROW={'origin': 'E02713', 'entrance_id': '102713', 'model': 'Cite11', 'sx': '0.847777790', 'sy': '1.027011991', 'sz': '1.088793102', 'shell_width': '14.107022429', 'shell_depth': '11.149241362', 'ground_storey_height': '3.688000058', 'upper_storey_height': '3.194007291', 'storeys': '3', 'door_width': '1.915977806', 'door_height': '2.816066878', 'door_local_x': '0.000000000', 'threshold_x': '2911.663264732', 'threshold_z': '1879.865015869', 'outward_x': '-0.058609456', 'outward_z': '-0.998280988'}
PROFILE=['Atelier des notes d entretien', 'Atelier des notes d entretien', 'occupants partagent volumes et formes', 'atelier_des_notes_d_entretien', 'volumes', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:duster:writingcase']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

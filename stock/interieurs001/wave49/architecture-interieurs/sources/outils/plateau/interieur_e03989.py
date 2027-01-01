"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03989'
SCENE='E03989'
ROW={'origin': 'E03989', 'entrance_id': '103989', 'model': 'Cite3', 'sx': '1.246666682', 'sy': '1.006468415', 'sz': '1.177586152', 'shell_width': '20.744533595', 'shell_depth': '12.058482193', 'ground_storey_height': '3.614228079', 'upper_storey_height': '3.130116771', 'storeys': '3', 'door_width': '2.817466702', 'door_height': '2.759736395', 'door_local_x': '0.000000000', 'threshold_x': '4216.454219208', 'threshold_z': '2142.366505127', 'outward_x': '0.360648051', 'outward_z': '-0.932701980'}
PROFILE=['Foyer des garants de courtes routes', 'Foyer des garants de courtes routes', 'occupants partagent carte et lettres', 'foyer_des_garants_de_courtes_routes', 'carte', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:quillstand:bridge']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

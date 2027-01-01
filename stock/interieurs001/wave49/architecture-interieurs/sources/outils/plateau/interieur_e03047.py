"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03047'
SCENE='E03047'
ROW={'origin': 'E03047', 'entrance_id': '103047', 'model': 'Cite1', 'sx': '1.187222260', 'sy': '1.065867901', 'sz': '0.975862077', 'shell_width': '19.755378410', 'shell_depth': '9.992827669', 'ground_storey_height': '3.983148345', 'upper_storey_height': '3.314849172', 'storeys': '3', 'door_width': '2.683122308', 'door_height': '2.922609784', 'door_local_x': '0.000000000', 'threshold_x': '3462.063224716', 'threshold_z': '1954.396218567', 'outward_x': '0.226821293', 'outward_z': '0.973936395'}
PROFILE=['Atelier des repères de charnières', 'Atelier des repères de charnières', 'occupants partagent formes et graphique', 'atelier_des_repères_de_charnières', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:measure:moulding']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

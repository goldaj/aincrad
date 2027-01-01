"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02061'
SCENE='E02061'
ROW={'origin': 'E02061', 'entrance_id': '102061', 'model': 'Cite9', 'sx': '1.109999991', 'sy': '1.024854660', 'sz': '1.198275855', 'shell_width': '18.470399858', 'shell_depth': '12.270344757', 'ground_storey_height': '3.829881865', 'upper_storey_height': '3.187297993', 'storeys': '3', 'door_width': '2.508599981', 'door_height': '2.810151478', 'door_local_x': '0.000000000', 'threshold_x': '1515.423804932', 'threshold_z': '1763.410863037', 'outward_x': '0.686833832', 'outward_z': '-0.726814480'}
PROFILE=['Maison des lecteurs de courriers', 'Maison des lecteurs de courriers', 'occupants partagent lettres et volumes', 'maison_des_lecteurs_de_courriers', 'lettres', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:bookrest:quillstand']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

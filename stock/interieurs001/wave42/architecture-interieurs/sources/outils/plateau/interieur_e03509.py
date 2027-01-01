"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03509'
SCENE='E03509'
ROW={'origin': 'E03509', 'entrance_id': '103509', 'model': 'Cite6', 'sx': '0.866666675', 'sy': '0.982558072', 'sz': '1.001724125', 'shell_width': '14.421333475', 'shell_depth': '10.257655044', 'ground_storey_height': '3.960691587', 'upper_storey_height': '3.055755603', 'storeys': '2', 'door_width': '1.958666686', 'door_height': '2.694174232', 'door_local_x': '0.000000000', 'threshold_x': '3936.641379547', 'threshold_z': '2040.160860291', 'outward_x': '0.214735330', 'outward_z': '-0.976672278'}
PROFILE=["Maison des sonneurs d'étage", "Maison des sonneurs d'étage", 'occupants partagent lettres et formes', "maison_des_sonneurs_d'étage", 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:bell:bookrest']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

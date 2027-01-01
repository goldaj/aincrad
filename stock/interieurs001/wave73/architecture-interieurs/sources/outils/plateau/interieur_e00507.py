"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00507'
SCENE='E00507'
ROW={'origin': 'E00507', 'entrance_id': '100507', 'model': 'Cite7', 'sx': '0.697222235', 'sy': '1.085903764', 'sz': '0.976724121', 'shell_width': '11.601777987', 'shell_depth': '10.001654996', 'ground_storey_height': '3.899480416', 'upper_storey_height': '3.377160705', 'storeys': '3', 'door_width': '1.575722251', 'door_height': '2.977548120', 'door_local_x': '0.000000000', 'threshold_x': '3309.149015045', 'threshold_z': '1390.396219177', 'outward_x': '0.385745035', 'outward_z': '-0.922605424'}
PROFILE=['Remise des époussettes des maîtres de bibliothèque', 'Remise des époussettes des maîtres de bibliothèque', 'occupants partagent effets et lettres', 'remise_des_époussettes_des_maîtres_de_bibliothèque', 'effets', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:bookrest:duster']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00890'
SCENE='E00890'
ROW={'origin': 'E00890', 'entrance_id': '100890', 'model': 'Cite1', 'sx': '1.228888840', 'sy': '1.042272687', 'sz': '1.262068994', 'shell_width': '20.448710293', 'shell_depth': '12.923586497', 'ground_storey_height': '3.894973031', 'upper_storey_height': '3.241468056', 'storeys': '3', 'door_width': '2.777288778', 'door_height': '2.857911708', 'door_local_x': '0.000000000', 'threshold_x': '4087.238758545', 'threshold_z': '1511.632865601', 'outward_x': '-0.513990473', 'outward_z': '0.857795893'}
PROFILE=['Maison des jardiniers de jeux de toupie', 'Maison des jardiniers de jeux de toupie', 'occupants partagent herbier et jetons', 'maison_des_jardiniers_de_jeux_de_toupie', 'herbier', 'effets', 'jetons', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:planter:top']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

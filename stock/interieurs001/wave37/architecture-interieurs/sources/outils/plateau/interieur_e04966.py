"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04966'
SCENE='E04966'
ROW={'origin': 'E04966', 'entrance_id': '104966', 'model': 'Cite4', 'sx': '1.356111143', 'sy': '1.057674170', 'sz': '0.953448280', 'shell_width': '22.565689418', 'shell_depth': '9.763310385', 'ground_storey_height': '4.049834395', 'upper_storey_height': '3.289366667', 'storeys': '2', 'door_width': '3.064811183', 'door_height': '2.900142573', 'door_local_x': '0.000000000', 'threshold_x': '4259.330447083', 'threshold_z': '2305.561193237', 'outward_x': '0.323752290', 'outward_z': '-0.946141879'}
PROFILE=['Atelier des herbiers des veillées', 'Atelier des herbiers des veillées', 'occupants partagent herbier et volumes', 'atelier_des_herbiers_des_veillées', 'herbier', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:herbariumopen:bookrest']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

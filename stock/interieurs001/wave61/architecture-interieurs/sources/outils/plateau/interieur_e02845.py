"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02845'
SCENE='E02845'
ROW={'origin': 'E02845', 'entrance_id': '102845', 'model': 'Cite7', 'sx': '1.043333353', 'sy': '0.958982706', 'sz': '0.856034508', 'shell_width': '17.361066989', 'shell_depth': '8.765793357', 'ground_storey_height': '3.443706897', 'upper_storey_height': '2.982436216', 'storeys': '3', 'door_width': '2.357933377', 'door_height': '2.629530580', 'door_local_x': '0.000000000', 'threshold_x': '3965.857415924', 'threshold_z': '1914.882403870', 'outward_x': '-0.313163807', 'outward_z': '0.949699126'}
PROFILE=['Atelier des navettes à motif de branches', 'Atelier des navettes à motif de branches', 'occupants partagent formes et herbier', 'atelier_des_navettes_à_motif_de_branches', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:shuttle:herbariumopen']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

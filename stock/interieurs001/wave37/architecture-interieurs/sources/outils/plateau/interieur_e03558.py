"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03558'
SCENE='E03558'
ROW={'origin': 'E03558', 'entrance_id': '103558', 'model': 'Cite2', 'sx': '0.865555539', 'sy': '0.953272581', 'sz': '0.868103455', 'shell_width': '14.402844163', 'shell_depth': '8.889379382', 'ground_storey_height': '3.842641774', 'upper_storey_height': '2.964677727', 'storeys': '2', 'door_width': '1.956155517', 'door_height': '2.613873417', 'door_local_x': '0.000000000', 'threshold_x': '864.626132202', 'threshold_z': '2059.948655396', 'outward_x': '0.602093752', 'outward_z': '0.798425396'}
PROFILE=['Salle des carnets de jardinage', 'Salle des carnets de jardinage', 'occupants partagent volumes et herbier', 'salle_des_carnets_de_jardinage', 'volumes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'framed:ledgeropen:rake']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

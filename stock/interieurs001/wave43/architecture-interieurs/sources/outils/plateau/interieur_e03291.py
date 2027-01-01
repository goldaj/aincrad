"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03291'
SCENE='E03291'
ROW={'origin': 'E03291', 'entrance_id': '103291', 'model': 'Cite3', 'sx': '0.696666660', 'sy': '1.067557693', 'sz': '0.916379289', 'shell_width': '11.592533218', 'shell_depth': '9.383723919', 'ground_storey_height': '3.833599674', 'upper_storey_height': '3.320104424', 'storeys': '3', 'door_width': '1.574466651', 'door_height': '2.927243193', 'door_local_x': '0.000000000', 'threshold_x': '3057.404648437', 'threshold_z': '1994.457613220', 'outward_x': '0.548731031', 'outward_z': '-0.835998956'}
PROFILE=['Salle des dessins de gouttières', 'Salle des dessins de gouttières', 'occupants partagent formes et carte', 'salle_des_dessins_de_gouttières', 'formes', 'effets', 'carte', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:moulding:bridge']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

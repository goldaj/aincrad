"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00342'
SCENE='E00342'
ROW={'origin': 'E00342', 'entrance_id': '100342', 'model': 'Cite7', 'sx': '0.998333349', 'sy': '1.034698725', 'sz': '0.917241354', 'shell_width': '16.612266929', 'shell_depth': '9.392551467', 'ground_storey_height': '3.715603121', 'upper_storey_height': '3.217913034', 'storeys': '3', 'door_width': '2.256233369', 'door_height': '2.837143903', 'door_local_x': '0.000000000', 'threshold_x': '3721.328123779', 'threshold_z': '1348.877287292', 'outward_x': '-0.157985721', 'outward_z': '0.987441397'}
PROFILE=['Remise des époussettes des artisans de pont', 'Remise des époussettes des artisans de pont', 'occupants partagent effets et formes', 'remise_des_époussettes_des_artisans_de_pont', 'effets', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:duster:bridge']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

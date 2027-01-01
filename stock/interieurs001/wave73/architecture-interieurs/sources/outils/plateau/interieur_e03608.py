"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03608'
SCENE='E03608'
ROW={'origin': 'E03608', 'entrance_id': '103608', 'model': 'Cite9', 'sx': '1.091111092', 'sy': '1.047910810', 'sz': '0.840517247', 'shell_width': '18.156088568', 'shell_depth': '8.606896607', 'ground_storey_height': '3.916042695', 'upper_storey_height': '3.259002618', 'storeys': '3', 'door_width': '2.465911067', 'door_height': '2.873371440', 'door_local_x': '0.000000000', 'threshold_x': '1305.958730469', 'threshold_z': '2064.639790344', 'outward_x': '0.422618256', 'outward_z': '-0.906307790'}
PROFILE=['Cabinet des flacons à outils de couture', 'Cabinet des flacons à outils de couture', 'occupants partagent effets et formes', 'cabinet_des_flacons_à_outils_de_couture', 'effets', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:bottle:shuttle']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

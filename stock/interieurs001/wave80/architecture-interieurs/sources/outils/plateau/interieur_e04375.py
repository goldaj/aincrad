"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04375'
SCENE='E04375'
ROW={'origin': 'E04375', 'entrance_id': '104375', 'model': 'Cite11', 'sx': '0.837777796', 'sy': '1.064645052', 'sz': '0.958620653', 'shell_width': '13.940622524', 'shell_depth': '9.816275484', 'ground_storey_height': '3.823140382', 'upper_storey_height': '3.311046112', 'storeys': '3', 'door_width': '1.893377819', 'door_height': '2.919256732', 'door_local_x': '0.000000000', 'threshold_x': '3616.999009094', 'threshold_z': '2217.905878601', 'outward_x': '0.525471628', 'outward_z': '0.850811124'}
PROFILE=['Cabinet des flacons pour époussettes de soie', 'Cabinet des flacons pour époussettes de soie', 'occupants partagent effets et formes', 'cabinet_des_flacons_pour_époussettes_de_soie', 'effets', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:bottle:duster']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

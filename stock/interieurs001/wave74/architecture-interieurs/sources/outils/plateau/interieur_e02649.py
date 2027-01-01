"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02649'
SCENE='E02649'
ROW={'origin': 'E02649', 'entrance_id': '102649', 'model': 'Cite3', 'sx': '1.300555520', 'sy': '1.152818680', 'sz': '1.228448317', 'shell_width': '21.641243855', 'shell_depth': '12.579310765', 'ground_storey_height': '4.139771879', 'upper_storey_height': '3.585266094', 'storeys': '3', 'door_width': '2.939255476', 'door_height': '3.161028820', 'door_local_x': '0.000000000', 'threshold_x': '3762.435681610', 'threshold_z': '1870.150303955', 'outward_x': '0.379294682', 'outward_z': '-0.925275929'}
PROFILE=['Remise des époussettes et porte-plumes', 'Remise des époussettes et porte-plumes', 'occupants partagent effets et lettres', 'remise_des_époussettes_et_porte-plumes', 'effets', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:duster:quillstand']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

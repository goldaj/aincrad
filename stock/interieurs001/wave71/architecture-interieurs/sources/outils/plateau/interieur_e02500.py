"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02500'
SCENE='E02500'
ROW={'origin': 'E02500', 'entrance_id': '102500', 'model': 'Cite0', 'sx': '1.003333355', 'sy': '1.075403094', 'sz': '1.122413818', 'shell_width': '16.695467020', 'shell_depth': '11.493517496', 'ground_storey_height': '4.117718448', 'upper_storey_height': '3.344503623', 'storeys': '2', 'door_width': '2.267533381', 'door_height': '2.948755285', 'door_local_x': '0.000000000', 'threshold_x': '4346.280789337', 'threshold_z': '1853.003752441', 'outward_x': '-0.330514382', 'outward_z': '0.943800955'}
PROFILE=['Cabinet des flacons et étiquettes de jardin', 'Cabinet des flacons et étiquettes de jardin', 'occupants partagent herbier et lettres', 'cabinet_des_flacons_et_étiquettes_de_jardin', 'herbier', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:bottle:gardenlabel']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01587'
SCENE='E01587'
ROW={'origin': 'E01587', 'entrance_id': '101587', 'model': 'Cite9', 'sx': '1.352777830', 'sy': '0.950481653', 'sz': '1.235344846', 'shell_width': '22.510223099', 'shell_depth': '12.649931227', 'ground_storey_height': '3.551949938', 'upper_storey_height': '2.955997941', 'storeys': '3', 'door_width': '3.057277897', 'door_height': '2.606220693', 'door_local_x': '0.000000000', 'threshold_x': '2753.912424927', 'threshold_z': '1665.762498779', 'outward_x': '-0.326888015', 'outward_z': '-0.945063080'}
PROFILE=['Cabinet des flacons à teinture de laine', 'Cabinet des flacons à teinture de laine', 'occupants partagent formes et effets', 'cabinet_des_flacons_à_teinture_de_laine', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:bottle:shuttle']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

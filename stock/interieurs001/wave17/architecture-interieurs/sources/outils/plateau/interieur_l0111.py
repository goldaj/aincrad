"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0111'
SCENE='L0111'
ROW={'origin': 'L0111', 'entrance_id': '300111', 'model': 'Logette2', 'sx': '1.312594126', 'sy': '1.031000018', 'sz': '1.320474540', 'shell_width': '12.243878004', 'shell_depth': '8.324271498', 'ground_storey_height': '4.174519073', 'upper_storey_height': '3.413641060', 'storeys': '3', 'door_width': '2.423048756', 'door_height': '2.966187052', 'door_local_x': '3.946970536', 'threshold_x': '2517.192188241', 'threshold_z': '3614.311898983', 'outward_x': '0.875295719', 'outward_z': '0.483588052'}
PROFILE=['Logette du tri des petits objets', 'Logette du tri des petits objets', 'foyer qui range accessoires de voyage', 'small_object_sort', 'boites', 'effets', 'formes', '574b41', '988776', '65766c', 'e3dac6', '463b33', 'pairedplinth:seedbox:clasp']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

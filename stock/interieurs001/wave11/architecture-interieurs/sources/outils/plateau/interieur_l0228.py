"""Original non-canonical reserved interior wave11; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v5 import construire as build,lancer
CLE='l0228'
SCENE='L0228'
ROW={'origin': 'L0228', 'entrance_id': '300228', 'model': 'Logette5', 'sx': '1.337539953', 'sy': '1.036100030', 'sz': '1.243275302', 'shell_width': '12.476572678', 'shell_depth': '7.837607501', 'ground_storey_height': '4.195169021', 'upper_storey_height': '3.430527199', 'storeys': '2', 'door_width': '2.469098752', 'door_height': '2.980859786', 'door_local_x': '4.021982637', 'threshold_x': '3288.615693942', 'threshold_z': '3840.544267457', 'outward_x': '-0.258819300', 'outward_z': '-0.965925758'}
PROFILE=['Cabinet des outils de brodeuse', 'Cabinet des outils de brodeuse', 'artisan de matériel textile', 'embroidery_stock', 'textile', 'réserve', 'formes', '434166', '7a60ab', '999067', 'bdace3', '547557', 'vie']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

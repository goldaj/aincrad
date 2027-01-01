"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00268'
SCENE='E00268'
ROW={'origin': 'E00268', 'entrance_id': '100268', 'model': 'Cite9', 'sx': '0.787222214', 'sy': '0.993450224', 'sz': '0.931896555', 'shell_width': '13.099377636', 'shell_depth': '9.542620725', 'ground_storey_height': '3.712523489', 'upper_storey_height': '3.089630198', 'storeys': '3', 'door_width': '1.779122203', 'door_height': '2.724040515', 'door_local_x': '0.000000000', 'threshold_x': '1988.839826965', 'threshold_z': '1314.506500549', 'outward_x': '0.586796432', 'outward_z': '-0.809734492'}
PROFILE=['Maison des poids de cuisine', 'Maison des poids de cuisine', 'occupants partagent tasses et formes', 'maison_des_poids_de_cuisine', 'tasses', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:scale:bottle']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

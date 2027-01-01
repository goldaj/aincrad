"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00488'
SCENE='E00488'
ROW={'origin': 'E00488', 'entrance_id': '100488', 'model': 'Cite9', 'sx': '1.012222245', 'sy': '1.056251407', 'sz': '0.842241395', 'shell_width': '16.843378154', 'shell_depth': '8.624551884', 'ground_storey_height': '3.947211507', 'upper_storey_height': '3.284941875', 'storeys': '3', 'door_width': '2.287622273', 'door_height': '2.896241357', 'door_local_x': '0.000000000', 'threshold_x': '1924.627535095', 'threshold_z': '1393.979383545', 'outward_x': '0.609315141', 'outward_z': '0.792928155'}
PROFILE=['Maison des lectrices jardinières', 'Maison des lectrices jardinières', 'occupants partagent lettres et herbier', 'maison_des_lectrices_jardinières', 'lettres', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bookrest:planter']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

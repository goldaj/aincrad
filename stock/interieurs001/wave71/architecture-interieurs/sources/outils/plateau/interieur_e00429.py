"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00429'
SCENE='E00429'
ROW={'origin': 'E00429', 'entrance_id': '100429', 'model': 'Cite7', 'sx': '0.886666674', 'sy': '0.960332215', 'sz': '1.081034517', 'shell_width': '14.754133451', 'shell_depth': '11.069793450', 'ground_storey_height': '3.448552983', 'upper_storey_height': '2.986633188', 'storeys': '3', 'door_width': '2.003866683', 'door_height': '2.633230933', 'door_local_x': '0.000000000', 'threshold_x': '3108.573849487', 'threshold_z': '1375.782017212', 'outward_x': '0.584249653', 'outward_z': '0.811573991'}
PROFILE=['Cabinet des flacons pour peintures sur tissu', 'Cabinet des flacons pour peintures sur tissu', 'occupants partagent graphique et formes', 'cabinet_des_flacons_pour_peintures_sur_tissu', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bottle:weavepanel']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

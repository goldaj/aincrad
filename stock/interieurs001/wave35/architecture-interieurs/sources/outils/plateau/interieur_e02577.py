"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02577'
SCENE='E02577'
ROW={'origin': 'E02577', 'entrance_id': '102577', 'model': 'Cite5', 'sx': '0.963888916', 'sy': '1.049282312', 'sz': '0.839655197', 'shell_width': '16.039111560', 'shell_depth': '8.598069218', 'ground_storey_height': '3.921168001', 'upper_storey_height': '3.263267992', 'storeys': '3', 'door_width': '2.178388950', 'door_height': '2.877132101', 'door_local_x': '0.000000000', 'threshold_x': '4276.944949646', 'threshold_z': '1866.075700378', 'outward_x': '-0.357064064', 'outward_z': '0.934079897'}
PROFILE=['Salle des pesées des graines', 'Salle des pesées des graines', 'occupants partagent herbier et formes', 'salle_des_pesées_des_graines', 'herbier', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:scale:seedbox']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

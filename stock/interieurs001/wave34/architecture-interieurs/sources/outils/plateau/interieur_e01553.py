"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01553'
SCENE='E01553'
ROW={'origin': 'E01553', 'entrance_id': '101553', 'model': 'Cite3', 'sx': '1.320000042', 'sy': '1.067915201', 'sz': '1.124137885', 'shell_width': '21.964800693', 'shell_depth': '11.511171944', 'ground_storey_height': '3.834883487', 'upper_storey_height': '3.321216276', 'storeys': '3', 'door_width': '2.983200094', 'door_height': '2.928223482', 'door_local_x': '0.000000000', 'threshold_x': '2576.101468391', 'threshold_z': '1670.369389648', 'outward_x': '0.074978724', 'outward_z': '0.997185134'}
PROFILE=['Salle des cahiers de jardin', 'Salle des cahiers de jardin', 'occupants partagent volumes et herbier', 'salle_des_cahiers_de_jardin', 'volumes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:rake:ledgeropen']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

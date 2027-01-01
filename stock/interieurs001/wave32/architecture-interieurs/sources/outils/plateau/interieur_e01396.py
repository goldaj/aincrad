"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01396'
SCENE='E01396'
ROW={'origin': 'E01396', 'entrance_id': '101396', 'model': 'Cite1', 'sx': '0.797777764', 'sy': '0.936371386', 'sz': '1.019827578', 'shell_width': '13.275021999', 'shell_depth': '10.443034403', 'ground_storey_height': '3.499219870', 'upper_storey_height': '2.912115011', 'storeys': '3', 'door_width': '1.802977747', 'door_height': '2.567530341', 'door_local_x': '0.000000000', 'threshold_x': '3177.985689087', 'threshold_z': '1634.752700806', 'outward_x': '-0.475777752', 'outward_z': '0.879565535'}
PROFILE=['Cercle des cahiers des jardiniers', 'Cercle des cahiers des jardiniers', 'occupants partagent volumes et herbier', 'cercle_des_cahiers_des_jardiniers', 'volumes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:rake:ledgeropen']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

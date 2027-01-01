"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04849'
SCENE='E04849'
ROW={'origin': 'E04849', 'entrance_id': '104849', 'model': 'Cite2', 'sx': '0.911111103', 'sy': '0.980657279', 'sz': '1.030172442', 'shell_width': '15.160888762', 'shell_depth': '10.548965808', 'ground_storey_height': '3.953029494', 'upper_storey_height': '3.049844139', 'storeys': '2', 'door_width': '2.059111094', 'door_height': '2.688962260', 'door_local_x': '0.000000000', 'threshold_x': '2958.065856781', 'threshold_z': '2296.815454102', 'outward_x': '-0.285186563', 'outward_z': '0.958472026'}
PROFILE=['Cercle des cahiers de jardin', 'Cercle des cahiers de jardin', 'occupants partagent volumes et herbier', 'cercle_des_cahiers_de_jardin', 'volumes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:ledgeropen:gardenlabel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

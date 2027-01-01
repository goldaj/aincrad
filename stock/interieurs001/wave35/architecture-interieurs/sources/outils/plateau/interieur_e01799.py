"""Original non-canonical reserved interior wave35; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01799'
SCENE='E01799'
ROW={'origin': 'E01799', 'entrance_id': '101799', 'model': 'Cite11', 'sx': '1.292777789', 'sy': '1.048676848', 'sz': '0.829310351', 'shell_width': '21.511822414', 'shell_depth': '8.492137989', 'ground_storey_height': '3.765798563', 'upper_storey_height': '3.261384999', 'storeys': '3', 'door_width': '2.921677804', 'door_height': '2.875471918', 'door_local_x': '0.000000000', 'threshold_x': '1535.330008545', 'threshold_z': '1707.310058289', 'outward_x': '0.678287937', 'outward_z': '-0.734796213'}
PROFILE=['Salle des cahiers de jardin', 'Salle des cahiers de jardin', 'occupants partagent volumes et herbier', 'salle_des_cahiers_de_jardin', 'volumes', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:ledgeropen:herbariumopen']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

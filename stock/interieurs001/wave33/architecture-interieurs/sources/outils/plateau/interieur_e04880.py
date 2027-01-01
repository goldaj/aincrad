"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04880'
SCENE='E04880'
ROW={'origin': 'E04880', 'entrance_id': '104880', 'model': 'Cite1', 'sx': '0.780555543', 'sy': '1.053373098', 'sz': '0.975862061', 'shell_width': '12.988444239', 'shell_depth': '9.992827502', 'ground_storey_height': '3.936455269', 'upper_storey_height': '3.275990336', 'storeys': '3', 'door_width': '1.764055528', 'door_height': '2.888349036', 'door_local_x': '0.000000000', 'threshold_x': '2492.737370911', 'threshold_z': '2292.588109741', 'outward_x': '0.573862350', 'outward_z': '-0.818951771'}
PROFILE=['Maison des bouquets et cahiers', 'Maison des bouquets et cahiers', 'occupants partagent herbier et volumes', 'maison_des_bouquets_et_cahiers', 'herbier', 'effets', 'volumes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:planter:ledgeropen']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

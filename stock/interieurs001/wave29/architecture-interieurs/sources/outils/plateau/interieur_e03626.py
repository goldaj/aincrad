"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03626'
SCENE='E03626'
ROW={'origin': 'E03626', 'entrance_id': '103626', 'model': 'Cite4', 'sx': '1.428333314', 'sy': '0.977431238', 'sz': '1.093103475', 'shell_width': '23.767466342', 'shell_depth': '11.193379580', 'ground_storey_height': '3.742584209', 'upper_storey_height': '3.039811149', 'storeys': '2', 'door_width': '3.228033289', 'door_height': '2.680116454', 'door_local_x': '0.000000000', 'threshold_x': '4741.743430481', 'threshold_z': '2070.055777893', 'outward_x': '-0.524728976', 'outward_z': '-0.851269347'}
PROFILE=['Maison des pots semés', 'Maison des pots semés', 'occupants partagent herbier et formes', 'maison_des_pots_semés', 'herbier', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'chestdesk:planter:seedbox']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

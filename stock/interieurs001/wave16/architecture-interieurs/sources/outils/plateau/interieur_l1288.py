"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1288'
SCENE='L1288'
ROW={'origin': 'L1288', 'entrance_id': '301288', 'model': 'Logette5', 'sx': '1.557644606', 'sy': '1.022799969', 'sz': '1.478943944', 'shell_width': '14.529708881', 'shell_depth': '9.323262623', 'ground_storey_height': '4.141317073', 'upper_storey_height': '3.386490696', 'storeys': '2', 'door_width': '2.875411942', 'door_height': '2.942595510', 'door_local_x': '4.683837329', 'threshold_x': '3139.358897028', 'threshold_z': '3936.156250653', 'outward_x': '1.000000000', 'outward_z': '0.000000020'}
PROFILE=['Logette des petites plantes séchées', 'Logette des petites plantes séchées', 'amateur conserve herbes décoratives', 'dry_herbs2', 'herbier', 'effets', 'pots', '574b41', '988776', '627e78', 'e3dac6', '463b33', 'pairedplinth:herbbox:planter']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

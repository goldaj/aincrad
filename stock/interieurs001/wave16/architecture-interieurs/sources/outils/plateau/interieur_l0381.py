"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l0381'
SCENE='L0381'
ROW={'origin': 'L0381', 'entrance_id': '300381', 'model': 'Logette3', 'sx': '1.247600813', 'sy': '0.953599989', 'sz': '1.234900308', 'shell_width': '11.637620385', 'shell_depth': '7.784811541', 'ground_storey_height': '3.861126357', 'upper_storey_height': '3.157369565', 'storeys': '3', 'door_width': '2.303071101', 'door_height': '2.743507170', 'door_local_x': '0.000000000', 'threshold_x': '2758.008466433', 'threshold_z': '4149.570034892', 'outward_x': '0.796741160', 'outward_z': '0.604320713'}
PROFILE=['Foyer des dessins de fête', 'Foyer des dessins de fête', 'famille peint motifs de fête', 'festival_drawings', 'graphique', 'effets', 'formes', '574b41', '988776', '9a7567', 'e3dac6', '463b33', 'framed:pigmenttray:slate']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

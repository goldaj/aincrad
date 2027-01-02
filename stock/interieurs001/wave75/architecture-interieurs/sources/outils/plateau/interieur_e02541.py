"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02541'
SCENE='E02541'
ROW={'origin': 'E02541', 'entrance_id': '102541', 'model': 'Cite9', 'sx': '1.077222223', 'sy': '0.978968441', 'sz': '1.037931041', 'shell_width': '17.924977783', 'shell_depth': '10.628413857', 'ground_storey_height': '3.658405066', 'upper_storey_height': '3.044591853', 'storeys': '3', 'door_width': '2.434522223', 'door_height': '2.684331467', 'door_local_x': '0.000000000', 'threshold_x': '4259.310550232', 'threshold_z': '1849.287383118', 'outward_x': '0.385906052', 'outward_z': '-0.922538085'}
PROFILE=['Atelier des chandeliers à motifs tissés', 'Atelier des chandeliers à motifs tissés', 'occupants partagent formes et effets', 'atelier_des_chandeliers_à_motifs_tissés', 'formes', 'effets', 'effets', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:candlestand:weavepanel']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

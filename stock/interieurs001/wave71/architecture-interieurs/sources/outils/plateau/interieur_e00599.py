"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00599'
SCENE='E00599'
ROW={'origin': 'E00599', 'entrance_id': '100599', 'model': 'Cite9', 'sx': '0.890555559', 'sy': '1.047588110', 'sz': '1.046551688', 'shell_width': '14.818844505', 'shell_depth': '10.716689283', 'ground_storey_height': '3.914836767', 'upper_storey_height': '3.257999022', 'storeys': '3', 'door_width': '2.012655564', 'door_height': '2.872486598', 'door_local_x': '0.000000000', 'threshold_x': '2076.422643318', 'threshold_z': '1417.966732788', 'outward_x': '-0.096540650', 'outward_z': '-0.995329043'}
PROFILE=['Atelier des peignes de broderie à lampe', 'Atelier des peignes de broderie à lampe', 'occupants partagent formes et effets', 'atelier_des_peignes_de_broderie_à_lampe', 'formes', 'effets', 'effets', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:comb:candlestand']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

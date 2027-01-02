"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01294'
SCENE='E01294'
ROW={'origin': 'E01294', 'entrance_id': '101294', 'model': 'Cite9', 'sx': '1.195555546', 'sy': '1.067520976', 'sz': '0.906896574', 'shell_width': '19.894044279', 'shell_depth': '9.286620916', 'ground_storey_height': '3.989325888', 'upper_storey_height': '3.319990236', 'storeys': '3', 'door_width': '2.701955533', 'door_height': '2.927142516', 'door_local_x': '0.000000000', 'threshold_x': '3354.881531372', 'threshold_z': '1604.137124634', 'outward_x': '0.551645894', 'outward_z': '-0.834078418'}
PROFILE=['Cabinet des peignes de pierres de jardin', 'Cabinet des peignes de pierres de jardin', 'occupants partagent formes et herbier', 'cabinet_des_peignes_de_pierres_de_jardin', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:comb:planter']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

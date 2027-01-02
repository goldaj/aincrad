"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00164'
SCENE='E00164'
ROW={'origin': 'E00164', 'entrance_id': '100164', 'model': 'Cite1', 'sx': '0.696666680', 'sy': '1.123459578', 'sz': '1.180172362', 'shell_width': '11.592533549', 'shell_depth': '12.084964991', 'ground_storey_height': '4.198368441', 'upper_storey_height': '3.493959286', 'storeys': '3', 'door_width': '1.574466696', 'door_height': '3.080526162', 'door_local_x': '0.000000000', 'threshold_x': '3571.883261185', 'threshold_z': '1283.186736450', 'outward_x': '-0.108693374', 'outward_z': '0.994075324'}
PROFILE=['Cabinet de clochettes à étalons de hauteur', 'Cabinet de clochettes à étalons de hauteur', 'occupants partagent formes et graphique', 'cabinet_de_clochettes_à_étalons_de_hauteur', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'desk:bell:measure']
INDEX=0
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02690'
SCENE='E02690'
ROW={'origin': 'E02690', 'entrance_id': '102690', 'model': 'Cite0', 'sx': '1.287777762', 'sy': '1.095916510', 'sz': '1.043103398', 'shell_width': '21.428621963', 'shell_depth': '10.681378797', 'ground_storey_height': '4.196264315', 'upper_storey_height': '3.408300345', 'storeys': '2', 'door_width': '2.910377743', 'door_height': '3.005003069', 'door_local_x': '0.000000000', 'threshold_x': '2950.941411877', 'threshold_z': '1877.408812256', 'outward_x': '-0.059654823', 'outward_z': '-0.998219065'}
PROFILE=['Cabinet des peintres de petites frises', 'Cabinet des peintres de petites frises', 'occupants partagent graphique et formes', 'cabinet_des_peintres_de_petites_frises', 'graphique', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:bottle:tilemodel']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

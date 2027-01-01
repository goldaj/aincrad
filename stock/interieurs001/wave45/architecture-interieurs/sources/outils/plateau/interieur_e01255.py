"""Original non-canonical reserved interior wave45; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01255'
SCENE='E01255'
ROW={'origin': 'E01255', 'entrance_id': '101255', 'model': 'Cite6', 'sx': '1.008888849', 'sy': '1.034753084', 'sz': '0.907758613', 'shell_width': '16.787910446', 'shell_depth': '9.295448202', 'ground_storey_height': '4.171089682', 'upper_storey_height': '3.218082092', 'storeys': '2', 'door_width': '2.280088799', 'door_height': '2.837292957', 'door_local_x': '0.000000000', 'threshold_x': '3883.671170654', 'threshold_z': '1602.449654541', 'outward_x': '-0.584957670', 'outward_z': '0.811063823'}
PROFILE=['Atelier des ornements de fioles', 'Atelier des ornements de fioles', 'occupants partagent graphique et formes', 'atelier_des_ornements_de_fioles', 'graphique', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:bottle:moulding']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

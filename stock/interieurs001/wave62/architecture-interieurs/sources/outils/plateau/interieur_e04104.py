"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04104'
SCENE='E04104'
ROW={'origin': 'E04104', 'entrance_id': '104104', 'model': 'Cite1', 'sx': '1.127222206', 'sy': '0.978367090', 'sz': '1.231034519', 'shell_width': '18.756977501', 'shell_depth': '12.605793471', 'ground_storey_height': '3.656157816', 'upper_storey_height': '3.042721651', 'storeys': '3', 'door_width': '2.547522185', 'door_height': '2.682682561', 'door_local_x': '0.000000000', 'threshold_x': '3904.429815979', 'threshold_z': '2174.014243164', 'outward_x': '-0.242768553', 'outward_z': '0.970084239'}
PROFILE=['Atelier des chandeliers de tables de fête de jardin', 'Atelier des chandeliers de tables de fête de jardin', 'occupants partagent formes et herbier', 'atelier_des_chandeliers_de_tables_de_fête_de_jardin', 'formes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:candlestand:planter']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

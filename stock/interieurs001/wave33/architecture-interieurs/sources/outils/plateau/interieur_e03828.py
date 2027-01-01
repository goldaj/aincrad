"""Original non-canonical reserved interior wave33; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03828'
SCENE='E03828'
ROW={'origin': 'E03828', 'entrance_id': '103828', 'model': 'Cite3', 'sx': '1.156111109', 'sy': '1.050632477', 'sz': '0.907758633', 'shell_width': '19.237688851', 'shell_depth': '9.295448400', 'ground_storey_height': '3.772821224', 'upper_storey_height': '3.267467003', 'storeys': '3', 'door_width': '2.612811106', 'door_height': '2.880834251', 'door_local_x': '0.000000000', 'threshold_x': '4760.584248047', 'threshold_z': '2121.687956543', 'outward_x': '0.467775552', 'outward_z': '0.883847291'}
PROFILE=['Atelier des petites cloches de bois', 'Atelier des petites cloches de bois', 'occupants partagent formes et graphique', 'atelier_des_petites_cloches_de_bois', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:bell:tilemodel']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

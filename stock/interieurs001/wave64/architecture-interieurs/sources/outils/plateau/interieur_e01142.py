"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01142'
SCENE='E01142'
ROW={'origin': 'E01142', 'entrance_id': '101142', 'model': 'Cite4', 'sx': '0.869444414', 'sy': '1.092749000', 'sz': '1.213793087', 'shell_width': '14.467555051', 'shell_depth': '12.429241213', 'ground_storey_height': '4.184135919', 'upper_storey_height': '3.398449389', 'storeys': '2', 'door_width': '1.964944376', 'door_height': '2.996317757', 'door_local_x': '0.000000000', 'threshold_x': '1489.909706726', 'threshold_z': '1574.527269897', 'outward_x': '0.585665243', 'outward_z': '0.810553035'}
PROFILE=['Bureau des parcours des cours de jardin de marché', 'Bureau des parcours des cours de jardin de marché', 'occupants partagent carte et herbier', 'bureau_des_parcours_des_cours_de_jardin_de_marché', 'carte', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:routeboard:planter']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

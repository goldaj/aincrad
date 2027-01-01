"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01136'
SCENE='E01136'
ROW={'origin': 'E01136', 'entrance_id': '101136', 'model': 'Cite6', 'sx': '0.824444421', 'sy': '1.028732538', 'sz': '1.122413798', 'shell_width': '13.718755171', 'shell_depth': '11.493517287', 'ground_storey_height': '4.146820862', 'upper_storey_height': '3.199358194', 'storeys': '2', 'door_width': '1.863244392', 'door_height': '2.820784620', 'door_local_x': '0.000000000', 'threshold_x': '2800.560826263', 'threshold_z': '1562.516066284', 'outward_x': '-0.269592179', 'outward_z': '-0.962974588'}
PROFILE=['Bureau des parcours des fontaines', 'Bureau des parcours des fontaines', 'occupants partagent carte et formes', 'bureau_des_parcours_des_fontaines', 'carte', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:routeboard:bottle']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

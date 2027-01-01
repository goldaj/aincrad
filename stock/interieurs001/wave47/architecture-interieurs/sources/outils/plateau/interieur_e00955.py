"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00955'
SCENE='E00955'
ROW={'origin': 'E00955', 'entrance_id': '100955', 'model': 'Cite10', 'sx': '1.089999974', 'sy': '1.017689586', 'sz': '0.925862083', 'shell_width': '18.137599575', 'shell_depth': '9.480827727', 'ground_storey_height': '4.102306720', 'upper_storey_height': '3.165014611', 'storeys': '2', 'door_width': '2.463399942', 'door_height': '2.790504844', 'door_local_x': '0.000000000', 'threshold_x': '3628.788493233', 'threshold_z': '1518.345070190', 'outward_x': '0.122042577', 'outward_z': '-0.992524866'}
PROFILE=['Foyer des copistes de sources', 'Foyer des copistes de sources', 'occupants partagent lettres et herbier', 'foyer_des_copistes_de_sources', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:writingcase:seedbox']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

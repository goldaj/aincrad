"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02547'
SCENE='E02547'
ROW={'origin': 'E02547', 'entrance_id': '102547', 'model': 'Cite11', 'sx': '1.354999965', 'sy': '0.949115336', 'sz': '0.956896568', 'shell_width': '22.547199416', 'shell_depth': '9.798620859', 'ground_storey_height': '3.408273171', 'upper_storey_height': '2.951748695', 'storeys': '3', 'door_width': '3.062299921', 'door_height': '2.602474251', 'door_local_x': '0.000000000', 'threshold_x': '2455.166331635', 'threshold_z': '1850.963110046', 'outward_x': '-0.131391350', 'outward_z': '-0.991330577'}
PROFILE=['Bureau des copistes de pierres de seuil', 'Bureau des copistes de pierres de seuil', 'occupants partagent lettres et formes', 'bureau_des_copistes_de_pierres_de_seuil', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:quillstand:modelarch']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00897'
SCENE='E00897'
ROW={'origin': 'E00897', 'entrance_id': '100897', 'model': 'Cite5', 'sx': '1.131666695', 'sy': '1.114768505', 'sz': '1.007758624', 'shell_width': '18.830933802', 'shell_depth': '10.319448306', 'ground_storey_height': '4.165889904', 'upper_storey_height': '3.466930051', 'storeys': '3', 'door_width': '2.557566730', 'door_height': '3.056695241', 'door_local_x': '0.000000000', 'threshold_x': '2410.077218323', 'threshold_z': '1504.668839417', 'outward_x': '0.588632124', 'outward_z': '-0.808401028'}
PROFILE=['Bureau des étalons de poids pour poussières', 'Bureau des étalons de poids pour poussières', 'occupants partagent formes et graphique', 'bureau_des_étalons_de_poids_pour_poussières', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:scale:duster']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01761'
SCENE='E01761'
ROW={'origin': 'E01761', 'entrance_id': '101761', 'model': 'Cite11', 'sx': '1.341111089', 'sy': '1.092481256', 'sz': '1.114655165', 'shell_width': '22.316088525', 'shell_depth': '11.414068890', 'ground_storey_height': '3.923100189', 'upper_storey_height': '3.397616705', 'storeys': '3', 'door_width': '3.030911062', 'door_height': '2.995583603', 'door_local_x': '0.000000000', 'threshold_x': '3940.742653809', 'threshold_z': '1698.533628235', 'outward_x': '0.622514634', 'outward_z': '-0.782608159'}
PROFILE=['Bureau des étalons de poids des petites planches', 'Bureau des étalons de poids des petites planches', 'occupants partagent graphique et formes', 'bureau_des_étalons_de_poids_des_petites_planches', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:scale:slate']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01997'
SCENE='E01997'
ROW={'origin': 'E01997', 'entrance_id': '101997', 'model': 'Cite3', 'sx': '1.278333300', 'sy': '1.061520815', 'sz': '1.099137970', 'shell_width': '21.271466105', 'shell_depth': '11.255172810', 'ground_storey_height': '3.811921246', 'upper_storey_height': '3.301329734', 'storeys': '3', 'door_width': '2.889033257', 'door_height': '2.910690074', 'door_local_x': '0.000000000', 'threshold_x': '4342.017143097', 'threshold_z': '1759.785171509', 'outward_x': '-0.343495795', 'outward_z': '0.939154215'}
PROFILE=['Atelier des carreaux de salles de musique', 'Atelier des carreaux de salles de musique', 'occupants partagent graphique et formes', 'atelier_des_carreaux_de_salles_de_musique', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:tilemodel:bell']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

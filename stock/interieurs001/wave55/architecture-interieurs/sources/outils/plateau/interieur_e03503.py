"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03503'
SCENE='E03503'
ROW={'origin': 'E03503', 'entrance_id': '103503', 'model': 'Cite10', 'sx': '1.001111129', 'sy': '1.004181862', 'sz': '1.129310303', 'shell_width': '16.658489182', 'shell_depth': '11.564137506', 'ground_storey_height': '4.047857085', 'upper_storey_height': '3.123005590', 'storeys': '2', 'door_width': '2.262511151', 'door_height': '2.753466665', 'door_local_x': '0.000000000', 'threshold_x': '4029.444197845', 'threshold_z': '2037.656920166', 'outward_x': '0.306858310', 'outward_z': '-0.951755209'}
PROFILE=['Atelier des supports de notices de fête', 'Atelier des supports de notices de fête', 'occupants partagent lettres et graphique', 'atelier_des_supports_de_notices_de_fête', 'lettres', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:rack:quillstand']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

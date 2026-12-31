"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e03836'
SCENE='E03836'
ROW={'origin': 'E03836', 'entrance_id': '103836', 'model': 'Cite10', 'sx': '1.429444487', 'sy': '0.967069268', 'sz': '1.132758584', 'shell_width': '23.785956267', 'shell_depth': '11.599447901', 'ground_storey_height': '3.898256220', 'upper_storey_height': '3.007585424', 'storeys': '2', 'door_width': '3.230544541', 'door_height': '2.651703933', 'door_local_x': '0.000000000', 'threshold_x': '1652.466233215', 'threshold_z': '2113.304546509', 'outward_x': '-0.319620898', 'outward_z': '-0.947545504'}
PROFILE=['Maison des amateurs de jeux de mémoire', 'Jeux de mémoire', 'amis qui comparent symboles et figurines', 'memoire_cadres', 'formes', 'assises', 'pions', '685040', 'b49370', '8b6276', 'ead8bd', '596e69', 'salon']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

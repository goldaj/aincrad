"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04199'
SCENE='E04199'
ROW={'origin': 'E04199', 'entrance_id': '104199', 'model': 'Cite5', 'sx': '1.340555565', 'sy': '1.046372533', 'sz': '1.132758602', 'shell_width': '22.306844609', 'shell_depth': '11.599448087', 'ground_storey_height': '3.910294155', 'upper_storey_height': '3.254218577', 'storeys': '3', 'door_width': '3.029655578', 'door_height': '2.869153485', 'door_local_x': '0.000000000', 'threshold_x': '3031.450727386', 'threshold_z': '2178.539759521', 'outward_x': '0.253589110', 'outward_z': '-0.967312030'}
PROFILE=['Atelier des tressages et cadres', 'Atelier des tressages et cadres', 'apprentis composent bois et tissus', 'tressages_cadres', 'textile', 'effets', 'formes', '574b41', '988776', '627e78', 'e3dac6', '463b33', 'chestdesk:weavepanel:moulding']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

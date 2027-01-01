"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00697'
SCENE='E00697'
ROW={'origin': 'E00697', 'entrance_id': '100697', 'model': 'Cite11', 'sx': '0.910000010', 'sy': '1.132597804', 'sz': '0.898275895', 'shell_width': '15.142400167', 'shell_depth': '9.198345163', 'ground_storey_height': '4.067158714', 'upper_storey_height': '3.522379171', 'storeys': '3', 'door_width': '2.056600023', 'door_height': '3.105583179', 'door_local_x': '0.000000000', 'threshold_x': '3833.778658142', 'threshold_z': '1455.795147400', 'outward_x': '-0.574291074', 'outward_z': '0.818651185'}
PROFILE=['Bureau des dessins de navettes', 'Bureau des dessins de navettes', 'occupants partagent lettres et graphique', 'bureau_des_dessins_de_navettes', 'lettres', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:shuttle:writingcase']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e04126'
SCENE='E04126'
ROW={'origin': 'E04126', 'entrance_id': '104126', 'model': 'Cite3', 'sx': '1.425555547', 'sy': '1.085651517', 'sz': '1.237068987', 'shell_width': '23.721244300', 'shell_depth': '12.667586429', 'ground_storey_height': '3.898574597', 'upper_storey_height': '3.376376218', 'storeys': '3', 'door_width': '3.221755536', 'door_height': '2.976856459', 'door_local_x': '0.000000000', 'threshold_x': '3854.095920410', 'threshold_z': '2177.635822754', 'outward_x': '-0.265892629', 'outward_z': '0.964002650'}
PROFILE=['Cercle des jardins dessinés', 'Cercle des jardins dessinés', 'artistes préparent plans simples de plantations', 'jardins_dessines', 'graphique', 'effets', 'herbier', '63503c', 'a48764', '8b6656', 'e9dfcf', '504033', 'framed:slate:gardenlabel']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

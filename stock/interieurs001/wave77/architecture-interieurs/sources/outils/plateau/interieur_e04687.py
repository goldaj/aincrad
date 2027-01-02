"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04687'
SCENE='E04687'
ROW={'origin': 'E04687', 'entrance_id': '104687', 'model': 'Cite1', 'sx': '1.010555543', 'sy': '1.008934617', 'sz': '0.983620685', 'shell_width': '16.815644243', 'shell_depth': '10.072275813', 'ground_storey_height': '3.770388664', 'upper_storey_height': '3.137786659', 'storeys': '3', 'door_width': '2.283855528', 'door_height': '2.766498720', 'door_local_x': '0.000000000', 'threshold_x': '1768.408297272', 'threshold_z': '2259.703250732', 'outward_x': '-0.355759508', 'outward_z': '-0.934577537'}
PROFILE=['École des dessins de lumière pour pierre', 'École des dessins de lumière pour pierre', 'occupants partagent graphique et formes', 'école_des_dessins_de_lumière_pour_pierre', 'graphique', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:slate:candlestand']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

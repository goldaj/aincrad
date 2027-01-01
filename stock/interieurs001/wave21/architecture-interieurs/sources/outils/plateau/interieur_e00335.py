"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00335'
SCENE='E00335'
ROW={'origin': 'E00335', 'entrance_id': '100335', 'model': 'Cite8', 'sx': '0.719444420', 'sy': '1.009342909', 'sz': '1.179310340', 'shell_width': '11.971555148', 'shell_depth': '12.076137885', 'ground_storey_height': '3.864773998', 'upper_storey_height': '3.139056447', 'storeys': '2', 'door_width': '1.625944389', 'door_height': '2.767618256', 'door_local_x': '0.000000000', 'threshold_x': '2765.936604614', 'threshold_z': '1335.651588745', 'outward_x': '0.330679122', 'outward_z': '-0.943743248'}
PROFILE=['Cercle du jeu de plateau familial', 'Cercle du jeu de plateau familial', 'familles jouent sans pari autour de table', 'jeu_plateau_familial', 'jetons', 'effets', 'pions', '6a5546', 'ac9674', '6c8390', 'e3dac6', '554437', 'steppedbench:gameboard:measure']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02346'
SCENE='E02346'
ROW={'origin': 'E02346', 'entrance_id': '102346', 'model': 'Cite11', 'sx': '1.121111090', 'sy': '0.950475752', 'sz': '0.917241393', 'shell_width': '18.655288538', 'shell_depth': '9.392551861', 'ground_storey_height': '3.413158427', 'upper_storey_height': '2.955979590', 'storeys': '3', 'door_width': '2.533711063', 'door_height': '2.606204513', 'door_local_x': '0.000000000', 'threshold_x': '1395.490720825', 'threshold_z': '1822.685402832', 'outward_x': '-0.640779905', 'outward_z': '0.767724634'}
PROFILE=['Cercle des jeux de règles illustrées', 'Cercle des jeux de règles illustrées', 'familles jouent sans pari autour de figures', 'jeux_regles_illustrees', 'jetons', 'effets', 'pions', '574b41', '988776', '627e78', 'e3dac6', '463b33', 'steppedbench:gameboard:slate']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

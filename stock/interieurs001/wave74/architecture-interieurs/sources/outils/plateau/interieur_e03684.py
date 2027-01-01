"""Original non-canonical reserved interior wave74; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03684'
SCENE='E03684'
ROW={'origin': 'E03684', 'entrance_id': '103684', 'model': 'Cite11', 'sx': '0.812777789', 'sy': '1.042770147', 'sz': '1.097413818', 'shell_width': '13.524622405', 'shell_depth': '11.237517492', 'ground_storey_height': '3.744587599', 'upper_storey_height': '3.243015158', 'storeys': '3', 'door_width': '1.836877803', 'door_height': '2.859275744', 'door_local_x': '0.000000000', 'threshold_x': '1297.785346527', 'threshold_z': '2093.415087280', 'outward_x': '-0.344315222', 'outward_z': '0.938854104'}
PROFILE=['Atelier des peignes de table de jeu', 'Atelier des peignes de table de jeu', 'occupants partagent formes et jetons', 'atelier_des_peignes_de_table_de_jeu', 'formes', 'effets', 'jetons', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:comb:gameboard']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

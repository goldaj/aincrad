"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03547'
SCENE='E03547'
ROW={'origin': 'E03547', 'entrance_id': '103547', 'model': 'Cite7', 'sx': '1.390000012', 'sy': '1.091994524', 'sz': '0.944827576', 'shell_width': '23.129600197', 'shell_depth': '9.675034381', 'ground_storey_height': '3.921352336', 'upper_storey_height': '3.396102970', 'storeys': '3', 'door_width': '3.141400027', 'door_height': '2.994248985', 'door_local_x': '0.000000000', 'threshold_x': '1044.523510170', 'threshold_z': '2058.627333374', 'outward_x': '-0.009599163', 'outward_z': '0.999953927'}
PROFILE=['Atelier des tables de jeux tranquilles', 'Atelier des tables de jeux tranquilles', 'amis préparent pions et plateaux sans pari', 'tables_jeu_tranquilles', 'jetons', 'effets', 'pions', '63503c', 'a48764', '6c8390', 'e8e0d2', '504033', 'steppedbench:gameboard:top']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

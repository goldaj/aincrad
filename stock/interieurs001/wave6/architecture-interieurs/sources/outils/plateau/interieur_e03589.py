"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e03589'
SCENE='E03589'
ROW={'origin': 'E03589', 'entrance_id': '103589', 'model': 'Cite3', 'sx': '1.386666721', 'sy': '0.937687397', 'sz': '0.864655172', 'shell_width': '23.074134237', 'shell_depth': '8.854068959', 'ground_storey_height': '3.367235443', 'upper_storey_height': '2.916207805', 'storeys': '3', 'door_width': '3.133866789', 'door_height': '2.571138843', 'door_local_x': '0.000000000', 'threshold_x': '2475.128923340', 'threshold_z': '2059.961629639', 'outward_x': '-0.632705314', 'outward_z': '-0.774392656'}
PROFILE=['Maison des voisins préparant des jeux', 'Préparation des jeux', 'amis fabriquant des jeux de plateau sans pari', 'jeux_preparation', 'tablier', 'tables', 'pions', '4b446a', '9473c9', '997067', 'c7afde', '577565', 'salon']
INDEX=19
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

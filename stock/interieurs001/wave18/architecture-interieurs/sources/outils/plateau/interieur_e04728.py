"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e04728'
SCENE='E04728'
ROW={'origin': 'E04728', 'entrance_id': '104728', 'model': 'Cite4', 'sx': '1.217222199', 'sy': '1.075773835', 'sz': '0.892241381', 'shell_width': '20.254577386', 'shell_depth': '9.136551740', 'ground_storey_height': '4.119138015', 'upper_storey_height': '3.345656627', 'storeys': '2', 'door_width': '2.750922169', 'door_height': '2.949771856', 'door_local_x': '0.000000000', 'threshold_x': '887.410297699', 'threshold_z': '2274.934499207', 'outward_x': '0.166424560', 'outward_z': '0.986054190'}
PROFILE=['Cercle des jardins de balcon', 'Cercle des jardins de balcon', 'habitants préparent pots et outils de jardin', 'jardins_balcon', 'pots', 'effets', 'herbier', '6a5546', 'ac9674', '87697e', 'e5dcc9', '554437', 'pairedplinth:planter:rake']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

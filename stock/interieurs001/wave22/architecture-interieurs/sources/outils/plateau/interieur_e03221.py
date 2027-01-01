"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e03221'
SCENE='E03221'
ROW={'origin': 'E03221', 'entrance_id': '103221', 'model': 'Cite8', 'sx': '1.053333360', 'sy': '1.011526585', 'sz': '0.918965499', 'shell_width': '17.527467115', 'shell_depth': '9.410206710', 'ground_storey_height': '3.873135293', 'upper_storey_height': '3.145847678', 'storeys': '2', 'door_width': '2.380533394', 'door_height': '2.773605895', 'door_local_x': '0.000000000', 'threshold_x': '2429.633531799', 'threshold_z': '1981.481759338', 'outward_x': '-0.668741406', 'outward_z': '-0.743495079'}
PROFILE=['Salle des modèles de cour', 'Salle des modèles de cour', 'bâtisseurs préparent petits cadres civils', 'modeles_cour', 'maquette', 'effets', 'plans', '6a5546', 'ac9674', '927b64', 'e8e0d2', '554437', 'chestdesk:modelarch:routeboard']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

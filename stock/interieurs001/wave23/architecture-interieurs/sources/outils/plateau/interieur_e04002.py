"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04002'
SCENE='E04002'
ROW={'origin': 'E04002', 'entrance_id': '104002', 'model': 'Cite5', 'sx': '1.395000051', 'sy': '1.034583330', 'sz': '1.156896551', 'shell_width': '23.212800840', 'shell_depth': '11.846620677', 'ground_storey_height': '3.866237905', 'upper_storey_height': '3.217554157', 'storeys': '3', 'door_width': '3.152700114', 'door_height': '2.836827491', 'door_local_x': '0.000000000', 'threshold_x': '3200.835151215', 'threshold_z': '2156.466701050', 'outward_x': '-0.235481365', 'outward_z': '0.971878864'}
PROFILE=['Atelier des accessoires de jardin', 'Atelier des accessoires de jardin', 'artisans préparent petites pièces de potager', 'accessoires_jardin', 'herbier', 'effets', 'pots', '594739', '9b826b', '8b6656', 'ded9ca', '44372c', 'pairedplinth:herbariumopen:planter']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

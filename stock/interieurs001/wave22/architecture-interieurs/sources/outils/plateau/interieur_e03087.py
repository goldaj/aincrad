"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e03087'
SCENE='E03087'
ROW={'origin': 'E03087', 'entrance_id': '103087', 'model': 'Cite7', 'sx': '1.198888924', 'sy': '1.001486897', 'sz': '0.995689667', 'shell_width': '19.949511690', 'shell_depth': '10.195862188', 'ground_storey_height': '3.596339449', 'upper_storey_height': '3.114624251', 'storeys': '3', 'door_width': '2.709488968', 'door_height': '2.746077073', 'door_local_x': '0.000000000', 'threshold_x': '3956.549962921', 'threshold_z': '1962.631376343', 'outward_x': '-0.288363388', 'outward_z': '0.957521048'}
PROFILE=['Atelier des petits objets de salon', 'Atelier des petits objets de salon', 'habitants fabriquent accessoires de loisir', 'objets_salon', 'formes', 'effets', 'jetons', '594739', '9b826b', '6c8390', 'e3dac6', '44372c', 'pairedplinth:gameboard:top']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

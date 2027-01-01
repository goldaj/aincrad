"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02557'
SCENE='E02557'
ROW={'origin': 'E02557', 'entrance_id': '102557', 'model': 'Cite3', 'sx': '0.694444421', 'sy': '1.079505682', 'sz': '0.968103478', 'shell_width': '11.555555164', 'shell_depth': '9.913379615', 'ground_storey_height': '3.876504904', 'upper_storey_height': '3.357262671', 'storeys': '3', 'door_width': '1.569444391', 'door_height': '2.960004580', 'door_local_x': '0.000000000', 'threshold_x': '3815.917396088', 'threshold_z': '1862.620436096', 'outward_x': '-0.448383223', 'outward_z': '0.893841421'}
PROFILE=['Atelier des mots et dessins', 'Atelier des mots et dessins', 'artistes préparent carnets illustrés', 'mots_dessins', 'graphique', 'effets', 'lettres', '63503c', 'a48764', '87697e', 'e5dcc9', '504033', 'chestdesk:ledgeropen:writingcase']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e02119'
SCENE='E02119'
ROW={'origin': 'E02119', 'entrance_id': '102119', 'model': 'Cite2', 'sx': '1.099999969', 'sy': '0.935633719', 'sz': '1.134482716', 'shell_width': '18.303999492', 'shell_depth': '11.617103013', 'ground_storey_height': '3.771539521', 'upper_storey_height': '2.909820866', 'storeys': '2', 'door_width': '2.485999931', 'door_height': '2.565507657', 'door_local_x': '0.000000000', 'threshold_x': '4529.856825104', 'threshold_z': '1781.994728394', 'outward_x': '-0.324247651', 'outward_z': '0.945972230'}
PROFILE=['Maison des guides et cartes privées', 'Maison des guides et cartes privées', 'amis conservent leurs notes de chemins', 'guides_cartes_privees', 'carte', 'effets', 'volumes', '6a5546', 'ac9674', '6f728a', 'e8e0d2', '554437', 'shelf:routeboard:bookrest']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

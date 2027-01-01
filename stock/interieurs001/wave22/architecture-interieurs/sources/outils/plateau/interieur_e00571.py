"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e00571'
SCENE='E00571'
ROW={'origin': 'E00571', 'entrance_id': '100571', 'model': 'Cite0', 'sx': '1.292777803', 'sy': '1.071083665', 'sz': '0.833620691', 'shell_width': '21.511822648', 'shell_depth': '8.536275881', 'ground_storey_height': '4.101179353', 'upper_storey_height': '3.331070198', 'storeys': '2', 'door_width': '2.921677836', 'door_height': '2.936911409', 'door_local_x': '0.000000000', 'threshold_x': '2305.593557281', 'threshold_z': '1411.426681824', 'outward_x': '0.567843716', 'outward_z': '-0.823136388'}
PROFILE=['Atelier des itinéraires d accueil', 'Atelier des itinéraires d accueil', 'guides du quartier dessinent parcours imaginaires', 'itineraire_accueil', 'carte', 'effets', 'lettres', '574b41', '988776', '8a815f', 'e5dcc9', '463b33', 'chestdesk:routeboard:writingcase']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

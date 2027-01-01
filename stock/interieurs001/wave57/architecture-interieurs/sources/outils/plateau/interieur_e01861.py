"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01861'
SCENE='E01861'
ROW={'origin': 'E01861', 'entrance_id': '101861', 'model': 'Cite9', 'sx': '1.070000032', 'sy': '1.041027427', 'sz': '1.221551732', 'shell_width': '17.804800525', 'shell_depth': '12.508689732', 'ground_storey_height': '3.890319494', 'upper_storey_height': '3.237595297', 'storeys': '3', 'door_width': '2.418200071', 'door_height': '2.854497204', 'door_local_x': '0.000000000', 'threshold_x': '1669.652161560', 'threshold_z': '1729.040119629', 'outward_x': '0.484809627', 'outward_z': '0.874619703'}
PROFILE=['Atelier des carreaux de salles de jeu', 'Atelier des carreaux de salles de jeu', 'occupants partagent graphique et jetons', 'atelier_des_carreaux_de_salles_de_jeu', 'graphique', 'effets', 'jetons', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:tilemodel:gameboard']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

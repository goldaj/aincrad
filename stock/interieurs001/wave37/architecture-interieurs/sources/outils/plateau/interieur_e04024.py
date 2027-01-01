"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04024'
SCENE='E04024'
ROW={'origin': 'E04024', 'entrance_id': '104024', 'model': 'Cite10', 'sx': '1.391666616', 'sy': '1.025501728', 'sz': '0.886206912', 'shell_width': '23.157332490', 'shell_depth': '9.074758776', 'ground_storey_height': '4.133797466', 'upper_storey_height': '3.189310374', 'storeys': '2', 'door_width': '3.145166552', 'door_height': '2.811925738', 'door_local_x': '0.000000000', 'threshold_x': '2886.709213562', 'threshold_z': '2151.764229736', 'outward_x': '-0.665751456', 'outward_z': '-0.746173572'}
PROFILE=['Atelier des carreaux de cour', 'Atelier des carreaux de cour', 'occupants partagent graphique et maquette', 'atelier_des_carreaux_de_cour', 'graphique', 'effets', 'maquette', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'shelf:tilemodel:modelarch']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

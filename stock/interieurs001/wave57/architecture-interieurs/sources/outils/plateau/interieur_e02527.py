"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02527'
SCENE='E02527'
ROW={'origin': 'E02527', 'entrance_id': '102527', 'model': 'Cite10', 'sx': '0.961111125', 'sy': '1.016187668', 'sz': '1.167241381', 'shell_width': '15.992889118', 'shell_depth': '11.952551746', 'ground_storey_height': '4.096252489', 'upper_storey_height': '3.160343647', 'storeys': '2', 'door_width': '2.172111142', 'door_height': '2.786386585', 'door_local_x': '0.000000000', 'threshold_x': '1010.822469177', 'threshold_z': '1856.599960632', 'outward_x': '0.515785902', 'outward_z': '0.856717516'}
PROFILE=['Maison des collecteurs de feuilles de jardin', 'Maison des collecteurs de feuilles de jardin', 'occupants partagent herbier et graphique', 'maison_des_collecteurs_de_feuilles_de_jardin', 'herbier', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:herbariumopen:measure']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

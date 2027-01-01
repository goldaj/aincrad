"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01724'
SCENE='E01724'
ROW={'origin': 'E01724', 'entrance_id': '101724', 'model': 'Cite8', 'sx': '1.394999985', 'sy': '0.956933916', 'sz': '1.194827559', 'shell_width': '23.212799743', 'shell_depth': '12.235034204', 'ground_storey_height': '3.664099963', 'upper_storey_height': '2.976064478', 'storeys': '2', 'door_width': '3.152699965', 'door_height': '2.623912797', 'door_local_x': '0.000000000', 'threshold_x': '1894.735209045', 'threshold_z': '1702.291867676', 'outward_x': '0.440566006', 'outward_z': '0.897720220'}
PROFILE=['Salle des toupies de récréation', 'Salle des toupies de récréation', 'occupants partagent jetons et graphique', 'salle_des_toupies_de_récréation', 'jetons', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:top:gameboard']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

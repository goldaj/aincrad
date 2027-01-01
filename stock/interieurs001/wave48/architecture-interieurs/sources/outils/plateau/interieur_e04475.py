"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04475'
SCENE='E04475'
ROW={'origin': 'E04475', 'entrance_id': '104475', 'model': 'Cite8', 'sx': '0.770555564', 'sy': '1.034146428', 'sz': '0.831896582', 'shell_width': '12.822044583', 'shell_depth': '8.518621004', 'ground_storey_height': '3.959746673', 'upper_storey_height': '3.216195391', 'storeys': '2', 'door_width': '1.741455574', 'door_height': '2.835629506', 'door_local_x': '0.000000000', 'threshold_x': '1532.819690247', 'threshold_z': '2226.284453125', 'outward_x': '0.370881626', 'outward_z': '-0.928680149'}
PROFILE=['Salle des dessins de toupies', 'Salle des dessins de toupies', 'occupants partagent jetons et graphique', 'salle_des_dessins_de_toupies', 'jetons', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:top:tilemodel']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

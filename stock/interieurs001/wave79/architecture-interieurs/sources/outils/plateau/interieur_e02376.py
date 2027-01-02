"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02376'
SCENE='E02376'
ROW={'origin': 'E02376', 'entrance_id': '102376', 'model': 'Cite5', 'sx': '1.081111103', 'sy': '1.038291216', 'sz': '1.097413794', 'shell_width': '17.989688762', 'shell_depth': '11.237517250', 'ground_storey_height': '3.880094274', 'upper_storey_height': '3.229085681', 'storeys': '3', 'door_width': '2.443311094', 'door_height': '2.846994514', 'door_local_x': '0.000000000', 'threshold_x': '2351.089209595', 'threshold_z': '1829.601478882', 'outward_x': '-0.525174654', 'outward_z': '0.850994467'}
PROFILE=['École des croquis de jardins sur ardoises', 'École des croquis de jardins sur ardoises', 'occupants partagent graphique et herbier', 'école_des_croquis_de_jardins_sur_ardoises', 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:slate:rake']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

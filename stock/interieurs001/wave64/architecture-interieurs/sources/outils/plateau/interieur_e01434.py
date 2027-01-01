"""Original non-canonical reserved interior wave64; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01434'
SCENE='E01434'
ROW={'origin': 'E01434', 'entrance_id': '101434', 'model': 'Cite4', 'sx': '1.326666635', 'sy': '1.056788683', 'sz': '0.875000001', 'shell_width': '22.075732814', 'shell_depth': '8.960000007', 'ground_storey_height': '4.046443867', 'upper_storey_height': '3.286612804', 'storeys': '2', 'door_width': '2.998266596', 'door_height': '2.897714569', 'door_local_x': '0.000000000', 'threshold_x': '3424.672443848', 'threshold_z': '1643.501637573', 'outward_x': '-0.539652694', 'outward_z': '0.841887742'}
PROFILE=['Atelier des bandes de tissage de tentures de marché fleuri', 'Atelier des bandes de tissage de tentures de marché fleuri', 'occupants partagent formes et herbier', 'atelier_des_bandes_de_tissage_de_tentures_de_marché_fleuri', 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:weavepanel:planter']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

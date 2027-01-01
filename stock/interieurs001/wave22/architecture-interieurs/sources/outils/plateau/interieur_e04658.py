"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e04658'
SCENE='E04658'
ROW={'origin': 'E04658', 'entrance_id': '104658', 'model': 'Cite4', 'sx': '1.377222195', 'sy': '1.038940668', 'sz': '0.907758650', 'shell_width': '22.916977330', 'shell_depth': '9.295448576', 'ground_storey_height': '3.978103818', 'upper_storey_height': '3.231105478', 'storeys': '2', 'door_width': '3.112522161', 'door_height': '2.848775312', 'door_local_x': '0.000000000', 'threshold_x': '639.470171814', 'threshold_z': '2256.134152222', 'outward_x': '0.583115930', 'outward_z': '-0.812388954'}
PROFILE=['Atelier des carnets de modèles', 'Atelier des carnets de modèles', 'artisans rassemblent petits motifs et mesures', 'carnets_modeles', 'graphique', 'effets', 'formes', '574b41', '988776', '65766c', 'e5dcc9', '463b33', 'chestdesk:ledgeropen:tilemodel']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

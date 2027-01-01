"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02048'
SCENE='E02048'
ROW={'origin': 'E02048', 'entrance_id': '102048', 'model': 'Cite10', 'sx': '1.406111125', 'sy': '1.016866565', 'sz': '0.953448282', 'shell_width': '23.397689120', 'shell_depth': '9.763310411', 'ground_storey_height': '4.098989123', 'upper_storey_height': '3.162455016', 'storeys': '2', 'door_width': '3.177811143', 'door_height': '2.788248121', 'door_local_x': '0.000000000', 'threshold_x': '1978.666292419', 'threshold_z': '1761.804594116', 'outward_x': '0.482671085', 'outward_z': '-0.875801704'}
PROFILE=['Atelier des modèles de bordures', 'Atelier des modèles de bordures', 'occupants partagent maquette et formes', 'atelier_des_modèles_de_bordures', 'maquette', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:moulding:modelarch']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

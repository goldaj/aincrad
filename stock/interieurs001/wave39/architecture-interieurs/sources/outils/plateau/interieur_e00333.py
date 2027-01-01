"""Original non-canonical reserved interior wave39; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00333'
SCENE='E00333'
ROW={'origin': 'E00333', 'entrance_id': '100333', 'model': 'Cite10', 'sx': '0.991666644', 'sy': '0.933475971', 'sz': '0.938793117', 'shell_width': '16.501332961', 'shell_depth': '9.613241521', 'ground_storey_height': '3.762841640', 'upper_storey_height': '2.903110271', 'storeys': '2', 'door_width': '2.241166616', 'door_height': '2.559591113', 'door_local_x': '0.000000000', 'threshold_x': '2312.036737366', 'threshold_z': '1336.899791260', 'outward_x': '0.590183067', 'outward_z': '-0.807269439'}
PROFILE=['Salle des dessins de tambourins', 'Salle des dessins de tambourins', 'occupants partagent graphique et formes', 'salle_des_dessins_de_tambourins', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:tilemodel:bell']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

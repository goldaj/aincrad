"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01122'
SCENE='E01122'
ROW={'origin': 'E01122', 'entrance_id': '101122', 'model': 'Cite10', 'sx': '0.946111126', 'sy': '0.973984778', 'sz': '0.953448252', 'shell_width': '15.743289144', 'shell_depth': '9.763310100', 'ground_storey_height': '3.926132640', 'upper_storey_height': '3.029092659', 'storeys': '2', 'door_width': '2.138211146', 'door_height': '2.670666261', 'door_local_x': '0.000000000', 'threshold_x': '2901.669389648', 'threshold_z': '1569.155734558', 'outward_x': '0.325568163', 'outward_z': '0.945518573'}
PROFILE=['Atelier des peintres de bordures', 'Atelier des peintres de bordures', 'occupants partagent graphique et formes', 'peintres_de_bordures', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:pigmenttray:tilemodel']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

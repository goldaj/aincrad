"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01577'
SCENE='E01577'
ROW={'origin': 'E01577', 'entrance_id': '101577', 'model': 'Cite9', 'sx': '1.052222227', 'sy': '0.981689334', 'sz': '1.104310328', 'shell_width': '17.508977863', 'shell_depth': '11.308137763', 'ground_storey_height': '3.668573041', 'upper_storey_height': '3.053053828', 'storeys': '3', 'door_width': '2.378022234', 'door_height': '2.691792154', 'door_local_x': '0.000000000', 'threshold_x': '1462.128618774', 'threshold_z': '1665.237207336', 'outward_x': '0.638230527', 'outward_z': '-0.769845305'}
PROFILE=['Cercle des dessins de carreaux', 'Cercle des dessins de carreaux', 'occupants partagent graphique et formes', 'cercle_des_dessins_de_carreaux', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:tilemodel:slate']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

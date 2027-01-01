"""Original non-canonical reserved interior wave54; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00997'
SCENE='E00997'
ROW={'origin': 'E00997', 'entrance_id': '100997', 'model': 'Cite9', 'sx': '1.044444414', 'sy': '0.964521706', 'sz': '0.922413808', 'shell_width': '17.379555053', 'shell_depth': '9.445517392', 'ground_storey_height': '3.604417616', 'upper_storey_height': '2.999662506', 'storeys': '3', 'door_width': '2.360444376', 'door_height': '2.644718518', 'door_local_x': '0.000000000', 'threshold_x': '2322.223730202', 'threshold_z': '1537.842325745', 'outward_x': '0.066448049', 'outward_z': '0.997789886'}
PROFILE=['Atelier des bandes de tissage mural', 'Atelier des bandes de tissage mural', 'occupants partagent formes et graphique', 'atelier_des_bandes_de_tissage_mural', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:weavepanel:measure']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

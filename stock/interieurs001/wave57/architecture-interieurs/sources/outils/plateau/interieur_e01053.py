"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01053'
SCENE='E01053'
ROW={'origin': 'E01053', 'entrance_id': '101053', 'model': 'Cite7', 'sx': '1.150555587', 'sy': '1.058462024', 'sz': '1.126724165', 'shell_width': '19.145244971', 'shell_depth': '11.537655445', 'ground_storey_height': '3.800937127', 'upper_storey_height': '3.291816894', 'storeys': '3', 'door_width': '2.600255627', 'door_height': '2.902302869', 'door_local_x': '0.000000000', 'threshold_x': '4080.545420227', 'threshold_z': '1541.373964233', 'outward_x': '0.430826114', 'outward_z': '-0.902434962'}
PROFILE=['Atelier des bandes de tissage de fenêtres', 'Atelier des bandes de tissage de fenêtres', 'occupants partagent formes et graphique', 'atelier_des_bandes_de_tissage_de_fenêtres', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:weavepanel:measure']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

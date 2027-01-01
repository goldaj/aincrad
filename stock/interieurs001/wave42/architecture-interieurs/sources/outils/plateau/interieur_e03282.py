"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03282'
SCENE='E03282'
ROW={'origin': 'E03282', 'entrance_id': '103282', 'model': 'Cite11', 'sx': '1.186666671', 'sy': '1.045967937', 'sz': '1.024137931', 'shell_width': '19.746133413', 'shell_depth': '10.487172415', 'ground_storey_height': '3.756070860', 'upper_storey_height': '3.252960283', 'storeys': '3', 'door_width': '2.681866677', 'door_height': '2.868044082', 'door_local_x': '0.000000000', 'threshold_x': '2706.061307678', 'threshold_z': '2000.613566589', 'outward_x': '0.652495258', 'outward_z': '0.757792807'}
PROFILE=['Atelier des étalons de largeur', 'Atelier des étalons de largeur', 'occupants partagent formes et graphique', 'atelier_des_étalons_de_largeur', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:measure:slate']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03521'
SCENE='E03521'
ROW={'origin': 'E03521', 'entrance_id': '103521', 'model': 'Cite11', 'sx': '1.128888905', 'sy': '0.952077210', 'sz': '1.249137958', 'shell_width': '18.784711382', 'shell_depth': '12.791172688', 'ground_storey_height': '3.418909261', 'upper_storey_height': '2.960960123', 'storeys': '3', 'door_width': '2.551288926', 'door_height': '2.610595710', 'door_local_x': '0.000000000', 'threshold_x': '1964.078553467', 'threshold_z': '2042.227750854', 'outward_x': '-0.470857931', 'outward_z': '-0.882209050'}
PROFILE=['Atelier des peignes et poids de calibrage', 'Atelier des peignes et poids de calibrage', 'occupants partagent formes et graphique', 'atelier_des_peignes_et_poids_de_calibrage', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:comb:scale']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

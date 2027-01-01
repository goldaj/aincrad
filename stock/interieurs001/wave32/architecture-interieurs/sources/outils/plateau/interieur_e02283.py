"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02283'
SCENE='E02283'
ROW={'origin': 'E02283', 'entrance_id': '102283', 'model': 'Cite4', 'sx': '1.323333361', 'sy': '0.991254926', 'sz': '1.179310347', 'shell_width': '22.020267131', 'shell_depth': '12.076137957', 'ground_storey_height': '3.795515111', 'upper_storey_height': '3.082802819', 'storeys': '2', 'door_width': '2.990733396', 'door_height': '2.718021006', 'door_local_x': '0.000000000', 'threshold_x': '1947.969358215', 'threshold_z': '1802.242476196', 'outward_x': '0.690503775', 'outward_z': '-0.723328788'}
PROFILE=['Atelier des formes de petites arches', 'Atelier des formes de petites arches', 'occupants partagent maquette et graphique', 'atelier_des_formes_de_petites_arches', 'maquette', 'effets', 'graphique', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:modelarch:slate']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

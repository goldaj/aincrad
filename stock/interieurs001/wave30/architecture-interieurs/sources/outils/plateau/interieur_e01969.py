"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01969'
SCENE='E01969'
ROW={'origin': 'E01969', 'entrance_id': '101969', 'model': 'Cite1', 'sx': '0.815000030', 'sy': '1.116100430', 'sz': '1.200862086', 'shell_width': '13.561600502', 'shell_depth': '12.296827761', 'ground_storey_height': '4.170867309', 'upper_storey_height': '3.471072339', 'storeys': '3', 'door_width': '1.841900068', 'door_height': '3.060347380', 'door_local_x': '0.000000000', 'threshold_x': '1383.042550354', 'threshold_z': '1744.559407043', 'outward_x': '0.668871159', 'outward_z': '-0.743378351'}
PROFILE=['Atelier des lettres en couleur', 'Atelier des lettres en couleur', 'occupants partagent lettres et graphique', 'atelier_des_lettres_en_couleur', 'lettres', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:writingcase:pigmenttray']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

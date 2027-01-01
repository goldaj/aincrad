"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02793'
SCENE='E02793'
ROW={'origin': 'E02793', 'entrance_id': '102793', 'model': 'Cite11', 'sx': '0.708333330', 'sy': '0.927917480', 'sz': '1.203448294', 'shell_width': '11.786666604', 'shell_depth': '12.323310532', 'ground_storey_height': '3.332151672', 'upper_storey_height': '2.885823364', 'storeys': '3', 'door_width': '1.600833325', 'door_height': '2.544349731', 'door_local_x': '0.000000000', 'threshold_x': '1037.190245056', 'threshold_z': '1895.441247559', 'outward_x': '-0.529030915', 'outward_z': '-0.848602552'}
PROFILE=['Cercle des joueurs de plateau à fenêtres', 'Cercle des joueurs de plateau à fenêtres', 'occupants partagent jetons et formes', 'cercle_des_joueurs_de_plateau_à_fenêtres', 'jetons', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:gameboard:measure']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

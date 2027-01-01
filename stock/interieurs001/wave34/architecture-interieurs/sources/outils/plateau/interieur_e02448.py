"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02448'
SCENE='E02448'
ROW={'origin': 'E02448', 'entrance_id': '102448', 'model': 'Cite4', 'sx': '1.321111096', 'sy': '1.091319084', 'sz': '0.887931039', 'shell_width': '21.983288633', 'shell_depth': '9.092413844', 'ground_storey_height': '4.178660773', 'upper_storey_height': '3.394002352', 'storeys': '2', 'door_width': '2.985711076', 'door_height': '2.992396929', 'door_local_x': '0.000000000', 'threshold_x': '4369.847060242', 'threshold_z': '1832.227085266', 'outward_x': '0.309514923', 'outward_z': '-0.950894585'}
PROFILE=['Maison des jardins de fenêtres', 'Maison des jardins de fenêtres', 'occupants partagent herbier et formes', 'maison_des_jardins_de_fenêtres', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:gardenlabel:seedbox']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

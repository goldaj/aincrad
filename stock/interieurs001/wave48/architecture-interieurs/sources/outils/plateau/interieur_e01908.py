"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01908'
SCENE='E01908'
ROW={'origin': 'E01908', 'entrance_id': '101908', 'model': 'Cite7', 'sx': '0.862777777', 'sy': '1.041995049', 'sz': '0.874999984', 'shell_width': '14.356622211', 'shell_depth': '8.959999837', 'ground_storey_height': '3.741804219', 'upper_storey_height': '3.240604601', 'storeys': '3', 'door_width': '1.949877776', 'door_height': '2.857150423', 'door_local_x': '0.000000000', 'threshold_x': '1249.673950500', 'threshold_z': '1731.319119568', 'outward_x': '-0.514738846', 'outward_z': '-0.857347024'}
PROFILE=['Maison des scribes de sobriété', 'Maison des scribes de sobriété', 'occupants partagent lettres et formes', 'maison_des_scribes_de_sobriété', 'lettres', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:quillstand:scale']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

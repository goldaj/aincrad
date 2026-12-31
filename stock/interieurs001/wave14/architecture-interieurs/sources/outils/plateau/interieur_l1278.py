"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l1278'
SCENE='L1278'
ROW={'origin': 'L1278', 'entrance_id': '301278', 'model': 'Logette5', 'sx': '1.512067556', 'sy': '0.959100008', 'sz': '1.532503605', 'shell_width': '14.104566166', 'shell_depth': '9.660902725', 'ground_storey_height': '3.883395932', 'upper_storey_height': '3.175580127', 'storeys': '2', 'door_width': '2.791276709', 'door_height': '2.759330723', 'door_local_x': '4.546787142', 'threshold_x': '2701.553095045', 'threshold_z': '4006.266759424', 'outward_x': '-1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des petits cadres d’école', 'Foyer des petits cadres d’école', 'précepteur prépare modèles de lecture', 'school_frames', 'graphique', 'effets', 'volumes', '52373b', '995a56', '6d9ea1', 'e3b6b6', '515573', 'vie']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

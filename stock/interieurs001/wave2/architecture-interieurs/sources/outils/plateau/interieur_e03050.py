"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e03050'
SCENE='E03050'
ROW={'origin': 'E03050', 'entrance_id': '103050', 'model': 'Rue4', 'sx': '1.124444402', 'sy': '1.005293965', 'sz': '1.074137906', 'shell_width': '18.710754851', 'shell_depth': '10.999172161', 'ground_storey_height': '3.975937633', 'upper_storey_height': '3.126464232', 'storeys': '2', 'door_width': '2.089217699', 'door_height': '2.683129593', 'door_local_x': '0.000000000', 'threshold_x': '2179.246077881', 'threshold_z': '1956.072702637', 'outward_x': '-0.177084747', 'outward_z': '0.984195607'}
PROFILE=['Librairie des histoires illustrées', 'Histoires illustrées', 'libraire et collectionneurs de dessins', 'album_rayons', 'volumes', 'bancs', 'graphique', '514737', 'b39d7c', '6e5275', 'e8cfb4', '825749', 'cabinet']
INDEX=14
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

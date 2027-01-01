"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04217'
SCENE='E04217'
ROW={'origin': 'E04217', 'entrance_id': '104217', 'model': 'Cite6', 'sx': '1.038333356', 'sy': '1.023085952', 'sz': '1.106896574', 'shell_width': '17.277867037', 'shell_depth': '11.334620920', 'ground_storey_height': '4.124059472', 'upper_storey_height': '3.181797310', 'storeys': '2', 'door_width': '2.346633384', 'door_height': '2.805301680', 'door_local_x': '0.000000000', 'threshold_x': '4746.175284424', 'threshold_z': '2191.962821960', 'outward_x': '0.459734863', 'outward_z': '0.888056223'}
PROFILE=['Atelier des petites navettes de tresse', 'Atelier des petites navettes de tresse', 'occupants partagent formes et graphique', 'atelier_des_petites_navettes_de_tresse', 'formes', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:shuttle:memorybox']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

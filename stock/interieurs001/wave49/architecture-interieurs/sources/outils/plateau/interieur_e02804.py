"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02804'
SCENE='E02804'
ROW={'origin': 'E02804', 'entrance_id': '102804', 'model': 'Cite10', 'sx': '1.218333287', 'sy': '0.971487045', 'sz': '1.169827623', 'shell_width': '20.273065897', 'shell_depth': '11.979034864', 'ground_storey_height': '3.916064280', 'upper_storey_height': '3.021324711', 'storeys': '2', 'door_width': '2.753433229', 'door_height': '2.663817478', 'door_local_x': '0.000000000', 'threshold_x': '1274.495946908', 'threshold_z': '1908.139365234', 'outward_x': '0.007679374', 'outward_z': '0.999970513'}
PROFILE=['Maison des porteurs de repas', 'Maison des porteurs de repas', 'occupants partagent formes et carte', 'maison_des_porteurs_de_repas', 'formes', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:breadboard:bridge']
INDEX=13
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

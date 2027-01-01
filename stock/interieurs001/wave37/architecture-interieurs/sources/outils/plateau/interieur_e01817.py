"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01817'
SCENE='E01817'
ROW={'origin': 'E01817', 'entrance_id': '101817', 'model': 'Cite2', 'sx': '1.216666624', 'sy': '1.037356496', 'sz': '0.889655159', 'shell_width': '20.245332625', 'shell_depth': '9.110068832', 'ground_storey_height': '4.181584035', 'upper_storey_height': '3.226178702', 'storeys': '2', 'door_width': '2.749666570', 'door_height': '2.844431512', 'door_local_x': '0.000000000', 'threshold_x': '3803.887990570', 'threshold_z': '1718.506183472', 'outward_x': '-0.459269840', 'outward_z': '0.888296805'}
PROFILE=['Maison des croquis de jardins suspendus', 'Maison des croquis de jardins suspendus', 'occupants partagent graphique et herbier', 'maison_des_croquis_de_jardins_suspendus', 'graphique', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'bench:slate:planter']
INDEX=8
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01544'
SCENE='E01544'
ROW={'origin': 'E01544', 'entrance_id': '101544', 'model': 'Cite4', 'sx': '0.742222218', 'sy': '0.950752497', 'sz': '0.968965528', 'shell_width': '12.350577715', 'shell_depth': '9.922207003', 'ground_storey_height': '3.640431310', 'upper_storey_height': '2.956840265', 'storeys': '2', 'door_width': '1.677422214', 'door_height': '2.606963346', 'door_local_x': '0.000000000', 'threshold_x': '1388.137563782', 'threshold_z': '1666.511074829', 'outward_x': '-0.687848008', 'outward_z': '0.725854750'}
PROFILE=['Maison des secrétaires de manufacture', 'Maison des secrétaires de manufacture', 'occupants partagent lettres et formes', 'maison_des_secrétaires_de_manufacture', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:writingcase:bookrest']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

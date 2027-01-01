"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02058'
SCENE='E02058'
ROW={'origin': 'E02058', 'entrance_id': '102058', 'model': 'Cite8', 'sx': '1.316111066', 'sy': '0.982110560', 'sz': '1.129310329', 'shell_width': '21.900088137', 'shell_depth': '11.564137773', 'ground_storey_height': '3.760501334', 'upper_storey_height': '3.054363841', 'storeys': '2', 'door_width': '2.974411009', 'door_height': '2.692947155', 'door_local_x': '0.000000000', 'threshold_x': '3068.059443970', 'threshold_z': '1772.261331482', 'outward_x': '-0.541414766', 'outward_z': '0.840755643'}
PROFILE=['Bureau des cartes de promenade', 'Bureau des cartes de promenade', 'occupants partagent carte et lettres', 'bureau_des_cartes_de_promenade', 'carte', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:bridge:bookrest']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

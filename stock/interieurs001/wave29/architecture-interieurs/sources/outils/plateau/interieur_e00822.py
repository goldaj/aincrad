"""Original non-canonical reserved interior wave29; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00822'
SCENE='E00822'
ROW={'origin': 'E00822', 'entrance_id': '100822', 'model': 'Cite11', 'sx': '1.395555505', 'sy': '1.004040122', 'sz': '1.146551728', 'shell_width': '23.222043607', 'shell_depth': '11.740689696', 'ground_storey_height': '3.605508078', 'upper_storey_height': '3.122564780', 'storeys': '3', 'door_width': '3.153955442', 'door_height': '2.753078015', 'door_local_x': '0.000000000', 'threshold_x': '2002.792705688', 'threshold_z': '1482.749805908', 'outward_x': '0.509792366', 'outward_z': '-0.860297474'}
PROFILE=['Cercle des pesées de graines', 'Cercle des pesées de graines', 'occupants partagent herbier et formes', 'cercle_des_pesées_de_graines', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:scale:seedbox']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

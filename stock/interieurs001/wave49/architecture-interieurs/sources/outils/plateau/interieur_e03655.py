"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03655'
SCENE='E03655'
ROW={'origin': 'E03655', 'entrance_id': '103655', 'model': 'Cite5', 'sx': '1.033333387', 'sy': '1.102347970', 'sz': '1.205172453', 'shell_width': '17.194667565', 'shell_depth': '12.340965920', 'ground_storey_height': '4.119474364', 'upper_storey_height': '3.428302187', 'storeys': '3', 'door_width': '2.335333455', 'door_height': '3.022638134', 'door_local_x': '0.000000000', 'threshold_x': '2181.881578979', 'threshold_z': '2087.515241089', 'outward_x': '-0.229879865', 'outward_z': '0.973219013'}
PROFILE=['Cercle des guides de promenade', 'Cercle des guides de promenade', 'occupants partagent carte et lettres', 'cercle_des_guides_de_promenade', 'carte', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:routeboard:bookrest']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

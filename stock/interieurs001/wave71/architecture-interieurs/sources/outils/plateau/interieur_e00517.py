"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00517'
SCENE='E00517'
ROW={'origin': 'E00517', 'entrance_id': '100517', 'model': 'Cite9', 'sx': '1.351111066', 'sy': '0.971767724', 'sz': '0.962068968', 'shell_width': '22.482488140', 'shell_depth': '9.851586227', 'ground_storey_height': '3.631495983', 'upper_storey_height': '3.022197620', 'storeys': '3', 'door_width': '3.053511009', 'door_height': '2.664587098', 'door_local_x': '0.000000000', 'threshold_x': '3751.823881607', 'threshold_z': '1403.872612000', 'outward_x': '-0.171757168', 'outward_z': '0.985139318'}
PROFILE=['Remise des outils pour entretien des jardins', 'Remise des outils pour entretien des jardins', 'occupants partagent effets et herbier', 'remise_des_outils_pour_entretien_des_jardins', 'effets', 'effets', 'herbier', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:duster:rake']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

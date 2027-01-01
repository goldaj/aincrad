"""Original non-canonical reserved interior wave66; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04057'
SCENE='E04057'
ROW={'origin': 'E04057', 'entrance_id': '104057', 'model': 'Cite5', 'sx': '0.886666666', 'sy': '1.089791179', 'sz': '1.124137967', 'shell_width': '14.754133326', 'shell_depth': '11.511172783', 'ground_storey_height': '4.072549635', 'upper_storey_height': '3.389250566', 'storeys': '3', 'door_width': '2.003866666', 'door_height': '2.988207412', 'door_local_x': '0.000000000', 'threshold_x': '1968.032340240', 'threshold_z': '2165.071217651', 'outward_x': '0.294040323', 'outward_z': '0.955793016'}
PROFILE=['Maison des gardes de tissus de voyage', 'Maison des gardes de tissus de voyage', 'occupants partagent formes et carte', 'maison_des_gardes_de_tissus_de_voyage', 'formes', 'effets', 'carte', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:loom:bridge']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

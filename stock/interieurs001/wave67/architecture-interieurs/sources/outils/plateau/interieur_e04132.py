"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04132'
SCENE='E04132'
ROW={'origin': 'E04132', 'entrance_id': '104132', 'model': 'Cite4', 'sx': '1.301111123', 'sy': '1.061840653', 'sz': '1.103448268', 'shell_width': '21.650489084', 'shell_depth': '11.299310269', 'ground_storey_height': '4.065787862', 'upper_storey_height': '3.302324432', 'storeys': '2', 'door_width': '2.940511138', 'door_height': '2.911567072', 'door_local_x': '0.000000000', 'threshold_x': '2727.744712830', 'threshold_z': '2176.464570313', 'outward_x': '0.669908472', 'outward_z': '0.742443695'}
PROFILE=['Foyer des herboristes de réserves de feuilles sèches', 'Foyer des herboristes de réserves de feuilles sèches', 'occupants partagent herbier et formes', 'foyer_des_herboristes_de_réserves_de_feuilles_sèches', 'herbier', 'effets', 'formes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'lowcase:herbbox:rake']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04935'
SCENE='E04935'
ROW={'origin': 'E04935', 'entrance_id': '104935', 'model': 'Cite11', 'sx': '1.422222208', 'sy': '1.088828564', 'sz': '0.887931052', 'shell_width': '23.665777539', 'shell_depth': '9.092413977', 'ground_storey_height': '3.909983372', 'upper_storey_height': '3.386256833', 'storeys': '3', 'door_width': '3.214222190', 'door_height': '2.985567922', 'door_local_x': '0.000000000', 'threshold_x': '1808.567423401', 'threshold_z': '2309.708276978', 'outward_x': '0.683528620', 'outward_z': '0.729923712'}
PROFILE=['Salle des ponts et passerelles', 'Salle des ponts et passerelles', 'occupants partagent maquette et plans', 'salle_des_ponts_et_passerelles', 'maquette', 'effets', 'plans', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:bridge:modelarch']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

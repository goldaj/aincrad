"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04066'
SCENE='E04066'
ROW={'origin': 'E04066', 'entrance_id': '104066', 'model': 'Cite9', 'sx': '1.000555581', 'sy': '0.979726315', 'sz': '0.838793127', 'shell_width': '16.649244870', 'shell_depth': '8.589241618', 'ground_storey_height': '3.661237237', 'upper_storey_height': '3.046948838', 'storeys': '3', 'door_width': '2.261255613', 'door_height': '2.686409554', 'door_local_x': '0.000000000', 'threshold_x': '3446.151524811', 'threshold_z': '2157.164157104', 'outward_x': '0.300705796', 'outward_z': '-0.953716952'}
PROFILE=['Foyer des herboristes des cours de danse', 'Foyer des herboristes des cours de danse', 'occupants partagent herbier et lettres', 'foyer_des_herboristes_des_cours_de_danse', 'herbier', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:herbbox:bookrest']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02410'
SCENE='E02410'
ROW={'origin': 'E02410', 'entrance_id': '102410', 'model': 'Cite11', 'sx': '1.363333357', 'sy': '1.113784909', 'sz': '0.949137965', 'shell_width': '22.685867065', 'shell_depth': '9.719172766', 'ground_storey_height': '3.999601609', 'upper_storey_height': '3.463871068', 'storeys': '3', 'door_width': '3.081133387', 'door_height': '3.053998221', 'door_local_x': '0.000000000', 'threshold_x': '1901.230715637', 'threshold_z': '1833.807918091', 'outward_x': '-0.678928866', 'outward_z': '0.734204056'}
PROFILE=['Salle des soirées de clochettes', 'Salle des soirées de clochettes', 'occupants partagent formes et volumes', 'salle_des_soirées_de_clochettes', 'formes', 'effets', 'volumes', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:bell:bookrest']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

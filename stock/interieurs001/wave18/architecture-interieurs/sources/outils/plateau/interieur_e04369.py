"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e04369'
SCENE='E04369'
ROW={'origin': 'E04369', 'entrance_id': '104369', 'model': 'Cite2', 'sx': '1.002777774', 'sy': '0.964391887', 'sz': '0.999999997', 'shell_width': '16.686222166', 'shell_depth': '10.239999974', 'ground_storey_height': '3.887463697', 'upper_storey_height': '2.999258769', 'storeys': '2', 'door_width': '2.266277770', 'door_height': '2.644362555', 'door_local_x': '0.000000000', 'threshold_x': '2955.242928314', 'threshold_z': '2207.946769714', 'outward_x': '0.346280793', 'outward_z': '-0.938130914'}
PROFILE=['Salle des ornements suspendus', 'Salle des ornements suspendus', 'artisan dispose clochettes et éléments décoratifs', 'ornements_suspendus', 'formes', 'effets', 'souvenirs', '735741', 'b18b5f', '927b64', 'e3dac6', '59422f', 'framed:bell:rings']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

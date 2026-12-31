"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e04554'
SCENE='E04554'
ROW={'origin': 'E04554', 'entrance_id': '104554', 'model': 'Cite7', 'sx': '1.078888882', 'sy': '1.063379765', 'sz': '0.914655164', 'shell_width': '17.952711003', 'shell_depth': '9.366068881', 'ground_storey_height': '3.818596735', 'upper_storey_height': '3.307111068', 'storeys': '3', 'door_width': '2.438288874', 'door_height': '2.915787314', 'door_local_x': '0.000000000', 'threshold_x': '3730.178127594', 'threshold_z': '2239.949990540', 'outward_x': '-0.523539856', 'outward_z': '-0.852001185'}
PROFILE=['Le salon des collections de voyage', 'Collections de voyage', 'couple et amis voyageurs qui exposent souvenirs', 'cabinet_memoire', 'souvenirs', 'réserve', 'coquilles', '655048', 'c6a889', '73596a', 'e0d1b4', '516e6f', 'galerie']
INDEX=25
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

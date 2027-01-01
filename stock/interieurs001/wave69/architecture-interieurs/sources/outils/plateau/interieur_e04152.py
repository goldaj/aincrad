"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04152'
SCENE='E04152'
ROW={'origin': 'E04152', 'entrance_id': '104152', 'model': 'Cite3', 'sx': '1.232777755', 'sy': '1.069800377', 'sz': '1.222413763', 'shell_width': '20.513421849', 'shell_depth': '12.517516933', 'ground_storey_height': '3.841653153', 'upper_storey_height': '3.327079172', 'storeys': '3', 'door_width': '2.786077727', 'door_height': '2.933392633', 'door_local_x': '0.000000000', 'threshold_x': '4413.658318329', 'threshold_z': '2170.034616089', 'outward_x': '0.373635446', 'outward_z': '-0.927575632'}
PROFILE=['Foyer des tisserands de lanières de jardin', 'Foyer des tisserands de lanières de jardin', 'occupants partagent formes et herbier', 'foyer_des_tisserands_de_lanières_de_jardin', 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:shuttle:rake']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

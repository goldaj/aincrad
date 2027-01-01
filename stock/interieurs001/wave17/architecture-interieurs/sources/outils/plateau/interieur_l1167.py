"""Original non-canonical reserved interior wave17; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10_1 import construire as build,lancer
CLE='l1167'
SCENE='L1167'
ROW={'origin': 'L1167', 'entrance_id': '301167', 'model': 'Logette1', 'sx': '1.599806547', 'sy': '0.999199986', 'sz': '1.541602373', 'shell_width': '14.922995472', 'shell_depth': '9.718261360', 'ground_storey_height': '4.045760745', 'upper_storey_height': '3.308351155', 'storeys': '2', 'door_width': '2.953242886', 'door_height': '2.874698361', 'door_local_x': '-4.810618287', 'threshold_x': '2545.927807471', 'threshold_z': '4004.470949111', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Foyer de la collection de carillons', 'Foyer de la collection de carillons', 'habitant assemble objets décoratifs inertes', 'chime_collect', 'souvenirs', 'effets', 'formes', '6a5546', 'ac9674', '927b64', 'ded9ca', '554437', 'pairedplinth:bell:memorybox']
INDEX=20
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

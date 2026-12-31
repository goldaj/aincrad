"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l1213'
SCENE='L1213'
ROW={'origin': 'L1213', 'entrance_id': '301213', 'model': 'Logette1', 'sx': '1.585330367', 'sy': '0.939700007', 'sz': '1.515478373', 'shell_width': '14.787961664', 'shell_depth': '9.553575661', 'ground_storey_height': '3.804845330', 'upper_storey_height': '3.111346725', 'storeys': '2', 'door_width': '2.926519858', 'door_height': '2.703516921', 'door_local_x': '-4.767088414', 'threshold_x': '2916.620605694', 'threshold_z': '3996.943184524', 'outward_x': '0.000000346', 'outward_z': '-1.000000000'}
PROFILE=['Foyer de la table des souvenirs', 'Foyer de la table des souvenirs', 'couple expose souvenirs de maison', 'memory_table', 'souvenirs', 'effets', 'lettres', '6a5546', 'ac9674', '87697e', 'ded9ca', '554437', 'pairedplinth:memorybox:bell']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

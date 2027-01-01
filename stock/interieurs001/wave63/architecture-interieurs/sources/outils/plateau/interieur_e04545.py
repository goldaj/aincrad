"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04545'
SCENE='E04545'
ROW={'origin': 'E04545', 'entrance_id': '104545', 'model': 'Cite0', 'sx': '0.861666638', 'sy': '1.058392167', 'sz': '0.840517260', 'shell_width': '14.338132854', 'shell_depth': '8.606896742', 'ground_storey_height': '4.052583608', 'upper_storey_height': '3.291599640', 'storeys': '2', 'door_width': '1.947366602', 'door_height': '2.902111322', 'door_local_x': '0.000000000', 'threshold_x': '2087.970960846', 'threshold_z': '2246.119435120', 'outward_x': '0.469625658', 'outward_z': '0.882865642'}
PROFILE=['Maison des nettoyeurs de coffres de fête de marché', 'Maison des nettoyeurs de coffres de fête de marché', 'occupants partagent formes et lettres', 'maison_des_nettoyeurs_de_coffres_de_fête_de_marché', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'shelf:duster:breadboard']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

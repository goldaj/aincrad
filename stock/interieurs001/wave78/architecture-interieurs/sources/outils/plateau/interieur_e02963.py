"""Original non-canonical reserved interior wave78; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02963'
SCENE='E02963'
ROW={'origin': 'E02963', 'entrance_id': '102963', 'model': 'Cite5', 'sx': '1.226111147', 'sy': '1.080951095', 'sz': '0.878448288', 'shell_width': '20.402489484', 'shell_depth': '8.995310474', 'ground_storey_height': '4.039514241', 'upper_storey_height': '3.361757904', 'storeys': '3', 'door_width': '2.771011192', 'door_height': '2.963967901', 'door_local_x': '0.000000000', 'threshold_x': '1140.406420279', 'threshold_z': '1937.865356445', 'outward_x': '-0.031934095', 'outward_z': '0.999489977'}
PROFILE=['Atelier des carreaux pour allées de serres', 'Atelier des carreaux pour allées de serres', 'occupants partagent formes et herbier', 'atelier_des_carreaux_pour_allées_de_serres', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:tilemodel:rake']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave46; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03205'
SCENE='E03205'
ROW={'origin': 'E03205', 'entrance_id': '103205', 'model': 'Cite5', 'sx': '1.220000015', 'sy': '1.081486225', 'sz': '1.093103446', 'shell_width': '20.300800247', 'shell_depth': '11.193379290', 'ground_storey_height': '4.041514023', 'upper_storey_height': '3.363422160', 'storeys': '3', 'door_width': '2.757200033', 'door_height': '2.965435229', 'door_local_x': '0.000000000', 'threshold_x': '899.099980774', 'threshold_z': '1977.809259338', 'outward_x': '-0.596785196', 'outward_z': '-0.802401040'}
PROFILE=['Maison des gardiens des coffres', 'Maison des gardiens des coffres', 'occupants partagent formes et lettres', 'maison_des_gardiens_des_coffres', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:memorybox:ledgeropen']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

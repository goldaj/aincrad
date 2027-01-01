"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01192'
SCENE='E01192'
ROW={'origin': 'E01192', 'entrance_id': '101192', 'model': 'Cite0', 'sx': '1.368888847', 'sy': '1.059031487', 'sz': '1.103448262', 'shell_width': '22.778310420', 'shell_depth': '11.299310203', 'ground_storey_height': '4.055031562', 'upper_storey_height': '3.293587923', 'storeys': '2', 'door_width': '3.093688795', 'door_height': '2.903864336', 'door_local_x': '0.000000000', 'threshold_x': '3861.781541138', 'threshold_z': '1587.338244324', 'outward_x': '-0.621011001', 'outward_z': '0.783801848'}
PROFILE=['Maison des registres des objets', 'Maison des registres des objets', 'occupants partagent lettres et formes', 'maison_des_registres_des_objets', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:writingcase:memorybox']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

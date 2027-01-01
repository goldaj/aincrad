"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00832'
SCENE='E00832'
ROW={'origin': 'E00832', 'entrance_id': '100832', 'model': 'Cite9', 'sx': '1.210555527', 'sy': '0.986223519', 'sz': '1.132758613', 'shell_width': '20.143643975', 'shell_depth': '11.599448200', 'ground_storey_height': '3.685517290', 'upper_storey_height': '3.067155144', 'storeys': '3', 'door_width': '2.735855492', 'door_height': '2.704224889', 'door_local_x': '0.000000000', 'threshold_x': '4023.095107117', 'threshold_z': '1485.769360352', 'outward_x': '0.462986658', 'outward_z': '-0.886365249'}
PROFILE=['Bureau des garde-mangers de confrérie', 'Bureau des garde-mangers de confrérie', 'occupants partagent lettres et formes', 'bureau_des_garde-mangers_de_confrérie', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:ledgeropen:breadboard']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

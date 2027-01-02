"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00499'
SCENE='E00499'
ROW={'origin': 'E00499', 'entrance_id': '100499', 'model': 'Cite1', 'sx': '1.320000035', 'sy': '1.088645816', 'sz': '1.144827611', 'shell_width': '21.964800576', 'shell_depth': '11.723034736', 'ground_storey_height': '4.068269414', 'upper_storey_height': '3.385688487', 'storeys': '3', 'door_width': '2.983200078', 'door_height': '2.985066827', 'door_local_x': '0.000000000', 'threshold_x': '3433.905666199', 'threshold_z': '1397.820908203', 'outward_x': '-0.592716248', 'outward_z': '0.805411354'}
PROFILE=['Cabinet des flacons de pigments et lettres', 'Cabinet des flacons de pigments et lettres', 'occupants partagent lettres et formes', 'cabinet_des_flacons_de_pigments_et_lettres', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:bottle:writingcase']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

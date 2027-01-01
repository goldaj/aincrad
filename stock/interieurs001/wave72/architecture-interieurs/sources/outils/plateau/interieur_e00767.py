"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00767'
SCENE='E00767'
ROW={'origin': 'E00767', 'entrance_id': '100767', 'model': 'Cite3', 'sx': '1.120000012', 'sy': '1.128658652', 'sz': '0.886206891', 'shell_width': '18.636800192', 'shell_depth': '9.074758560', 'ground_storey_height': '4.053013220', 'upper_storey_height': '3.510128409', 'storeys': '3', 'door_width': '2.531200026', 'door_height': '3.094782025', 'door_local_x': '0.000000000', 'threshold_x': '2664.157823792', 'threshold_z': '1476.305960388', 'outward_x': '0.477772148', 'outward_z': '0.878483793'}
PROFILE=['Bureau des étalons de pesée pour poterie', 'Bureau des étalons de pesée pour poterie', 'occupants partagent formes et effets', 'bureau_des_étalons_de_pesée_pour_poterie', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:scale:bottle']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

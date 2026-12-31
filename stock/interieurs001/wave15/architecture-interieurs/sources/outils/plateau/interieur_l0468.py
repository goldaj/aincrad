"""Original non-canonical reserved interior wave15; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v9_1 import construire as build,lancer
CLE='l0468'
SCENE='L0468'
ROW={'origin': 'L0468', 'entrance_id': '300468', 'model': 'Logette1', 'sx': '1.133026719', 'sy': '0.956200004', 'sz': '1.128446102', 'shell_width': '10.568873236', 'shell_depth': '7.113724228', 'ground_storey_height': '3.871653815', 'upper_storey_height': '3.165978212', 'storeys': '2', 'door_width': '2.091567323', 'door_height': '2.750987410', 'door_local_x': '-3.407011344', 'threshold_x': '2577.194800454', 'threshold_z': '4516.959746882', 'outward_x': '1.000000000', 'outward_z': '0.000000327'}
PROFILE=['Foyer des petits jouets', 'Foyer des petits jouets', 'famille classe jouets de bois et perles', 'little_toys', 'pions', 'effets', 'jetons', '574b41', '988776', '6d795e', 'e8e0d2', '463b33', 'shelf:top:beadtray']
INDEX=14
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

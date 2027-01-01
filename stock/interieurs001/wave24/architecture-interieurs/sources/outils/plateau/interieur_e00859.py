"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00859'
SCENE='E00859'
ROW={'origin': 'E00859', 'entrance_id': '100859', 'model': 'Cite9', 'sx': '1.066111103', 'sy': '1.021900415', 'sz': '1.230172408', 'shell_width': '17.740088751', 'shell_depth': '12.596965455', 'ground_storey_height': '3.818841852', 'upper_storey_height': '3.178110292', 'storeys': '3', 'door_width': '2.409411092', 'door_height': '2.802050939', 'door_local_x': '0.000000000', 'threshold_x': '3489.514271545', 'threshold_z': '1502.976170959', 'outward_x': '-0.602651026', 'outward_z': '0.798004850'}
PROFILE=['Maison des lettres au réveil', 'Maison des lettres au réveil', 'couple lecteur garde livres et correspondance', 'lettres_reveil', 'lettres', 'effets', 'volumes', '63503c', 'a48764', '8b6656', 'e8e0d2', '504033', 'desk:writingcase:ledgeropen']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

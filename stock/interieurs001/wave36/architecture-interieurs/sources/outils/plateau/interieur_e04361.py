"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04361'
SCENE='E04361'
ROW={'origin': 'E04361', 'entrance_id': '104361', 'model': 'Cite1', 'sx': '1.418888905', 'sy': '1.073333621', 'sz': '1.167241401', 'shell_width': '23.610311373', 'shell_depth': '11.952551942', 'ground_storey_height': '4.011047742', 'upper_storey_height': '3.338067561', 'storeys': '3', 'door_width': '3.206688924', 'door_height': '2.943080789', 'door_local_x': '0.000000000', 'threshold_x': '4420.403229370', 'threshold_z': '2217.453377686', 'outward_x': '-0.304033051', 'outward_z': '0.952661484'}
PROFILE=['Cercle des peignes de voyage', 'Cercle des peignes de voyage', 'occupants partagent formes et textile', 'cercle_des_peignes_de_voyage', 'formes', 'effets', 'textile', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:comb:braidframe']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04727'
SCENE='E04727'
ROW={'origin': 'E04727', 'entrance_id': '104727', 'model': 'Cite11', 'sx': '0.725000017', 'sy': '0.995598912', 'sz': '1.117241377', 'shell_width': '12.064000285', 'shell_depth': '11.440551703', 'ground_storey_height': '3.575195694', 'upper_storey_height': '3.096312617', 'storeys': '3', 'door_width': '1.638500039', 'door_height': '2.729932217', 'door_local_x': '0.000000000', 'threshold_x': '4891.793700256', 'threshold_z': '2265.542402954', 'outward_x': '-0.637423977', 'outward_z': '-0.770513253'}
PROFILE=['Maison des couturiers collectifs', 'Maison des couturiers collectifs', 'occupants partagent formes et lettres', 'maison_des_couturiers_collectifs', 'formes', 'effets', 'lettres', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'framed:shuttle:ledgeropen']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

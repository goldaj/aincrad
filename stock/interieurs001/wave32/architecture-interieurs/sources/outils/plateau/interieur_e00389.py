"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00389'
SCENE='E00389'
ROW={'origin': 'E00389', 'entrance_id': '100389', 'model': 'Cite3', 'sx': '0.949444433', 'sy': '1.064789653', 'sz': '0.846551726', 'shell_width': '15.798755370', 'shell_depth': '8.668689671', 'ground_storey_height': '3.823659643', 'upper_storey_height': '3.311495820', 'storeys': '3', 'door_width': '2.145744419', 'door_height': '2.919653228', 'door_local_x': '0.000000000', 'threshold_x': '3419.022395935', 'threshold_z': '1354.235401001', 'outward_x': '0.321274183', 'outward_z': '-0.946986219'}
PROFILE=['Cercle des outils du foyer', 'Cercle des outils du foyer', 'occupants partagent formes et souvenirs', 'cercle_des_outils_du_foyer', 'formes', 'effets', 'souvenirs', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:duster:memorybox']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

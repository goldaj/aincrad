"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03265'
SCENE='E03265'
ROW={'origin': 'E03265', 'entrance_id': '103265', 'model': 'Cite9', 'sx': '1.126111121', 'sy': '1.118164301', 'sz': '1.245689653', 'shell_width': '18.738489056', 'shell_depth': '12.755862049', 'ground_storey_height': '4.178579993', 'upper_storey_height': '3.477490976', 'storeys': '3', 'door_width': '2.545011134', 'door_height': '3.066006513', 'door_local_x': '0.000000000', 'threshold_x': '4006.117471924', 'threshold_z': '2000.312446289', 'outward_x': '-0.274798385', 'outward_z': '0.961501871'}
PROFILE=['Cercle des joueurs de toupie', 'Cercle des joueurs de toupie', 'occupants partagent jetons et graphique', 'cercle_des_joueurs_de_toupie', 'jetons', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'counter:top:slate']
INDEX=18
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

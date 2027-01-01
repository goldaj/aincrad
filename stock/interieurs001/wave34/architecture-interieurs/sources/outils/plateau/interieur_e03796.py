"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03796'
SCENE='E03796'
ROW={'origin': 'E03796', 'entrance_id': '103796', 'model': 'Cite8', 'sx': '0.742777793', 'sy': '1.081254601', 'sz': '1.265517254', 'shell_width': '12.359822475', 'shell_depth': '12.958896681', 'ground_storey_height': '4.140123869', 'upper_storey_height': '3.362701811', 'storeys': '2', 'door_width': '1.678677812', 'door_height': '2.964800117', 'door_local_x': '0.000000000', 'threshold_x': '3197.906870422', 'threshold_z': '2116.848809814', 'outward_x': '-0.319951619', 'outward_z': '0.947433882'}
PROFILE=['Cercle des cartes des petites rues', 'Cercle des cartes des petites rues', 'occupants partagent carte et graphique', 'cercle_des_cartes_des_petites_rues', 'carte', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:routeboard:slate']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

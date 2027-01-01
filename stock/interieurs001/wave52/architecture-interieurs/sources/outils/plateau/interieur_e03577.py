"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03577'
SCENE='E03577'
ROW={'origin': 'E03577', 'entrance_id': '103577', 'model': 'Cite0', 'sx': '1.291666645', 'sy': '1.063467383', 'sz': '0.847413781', 'shell_width': '21.493332973', 'shell_depth': '8.677517121', 'ground_storey_height': '4.072016611', 'upper_storey_height': '3.307383562', 'storeys': '2', 'door_width': '2.919166618', 'door_height': '2.916027565', 'door_local_x': '0.000000000', 'threshold_x': '3865.081065826', 'threshold_z': '2056.102323608', 'outward_x': '0.269928291', 'outward_z': '-0.962880428'}
PROFILE=['Atelier des étiquettes de jardins', 'Atelier des étiquettes de jardins', 'occupants partagent herbier et graphique', 'atelier_des_étiquettes_de_jardins', 'herbier', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:gardenlabel:slate']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

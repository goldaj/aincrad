"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04571'
SCENE='E04571'
ROW={'origin': 'E04571', 'entrance_id': '104571', 'model': 'Cite1', 'sx': '1.262777819', 'sy': '1.011875987', 'sz': '1.018103446', 'shell_width': '21.012622900', 'shell_depth': '10.425379287', 'ground_storey_height': '3.781380564', 'upper_storey_height': '3.146934320', 'storeys': '3', 'door_width': '2.853877870', 'door_height': '2.774563956', 'door_local_x': '0.000000000', 'threshold_x': '3866.904715881', 'threshold_z': '2251.003390198', 'outward_x': '-0.259998937', 'outward_z': '0.965608903'}
PROFILE=['École des dessins de carreaux en lumière', 'École des dessins de carreaux en lumière', 'occupants partagent graphique et formes', 'école_des_dessins_de_carreaux_en_lumière', 'graphique', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:slate:candlestand']
INDEX=28
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

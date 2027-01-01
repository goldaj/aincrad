"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e01185'
SCENE='E01185'
ROW={'origin': 'E01185', 'entrance_id': '101185', 'model': 'Cite0', 'sx': '0.961666666', 'sy': '1.046235919', 'sz': '1.247413753', 'shell_width': '16.002133326', 'shell_depth': '12.773516834', 'ground_storey_height': '4.006037334', 'upper_storey_height': '3.253793708', 'storeys': '2', 'door_width': '2.173366666', 'door_height': '2.868778890', 'door_local_x': '0.000000000', 'threshold_x': '3540.256043701', 'threshold_z': '1575.233864746', 'outward_x': '0.522349716', 'outward_z': '-0.852731361'}
PROFILE=['École du dessin de façade', 'École du dessin de façade', 'apprentis dessinent décors simples de maisons', 'dessin_facade', 'graphique', 'effets', 'plans', '735741', 'b18b5f', '927b64', 'ded9ca', '59422f', 'framed:slate:moulding']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

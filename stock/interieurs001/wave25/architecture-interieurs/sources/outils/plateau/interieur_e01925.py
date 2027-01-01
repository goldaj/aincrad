"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01925'
SCENE='E01925'
ROW={'origin': 'E01925', 'entrance_id': '101925', 'model': 'Cite11', 'sx': '0.740555535', 'sy': '1.145658493', 'sz': '0.924137954', 'shell_width': '12.322844105', 'shell_depth': '9.463172653', 'ground_storey_height': '4.114059649', 'upper_storey_height': '3.562997913', 'storeys': '3', 'door_width': '1.673655509', 'door_height': '3.141395588', 'door_local_x': '0.000000000', 'threshold_x': '4410.265127411', 'threshold_z': '1743.975306702', 'outward_x': '-0.353964594', 'outward_z': '0.935258823'}
PROFILE=['Maison des coutures de fête', 'Maison des coutures de fête', 'occupants partagent textile et formes', 'coutures_de_fête', 'textile', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:sewingbox:weavepanel']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

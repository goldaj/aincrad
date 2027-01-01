"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04731'
SCENE='E04731'
ROW={'origin': 'E04731', 'entrance_id': '104731', 'model': 'Cite3', 'sx': '1.079999980', 'sy': '1.099694729', 'sz': '1.060344859', 'shell_width': '17.971199668', 'shell_depth': '10.857931355', 'ground_storey_height': '3.949003771', 'upper_storey_height': '3.420050607', 'storeys': '3', 'door_width': '2.440799955', 'door_height': '3.015362947', 'door_local_x': '0.000000000', 'threshold_x': '1994.764462280', 'threshold_z': '2276.393324585', 'outward_x': '0.297374891', 'outward_z': '0.954760794'}
PROFILE=['Cabinet de pesée des petites étoffes', 'Cabinet de pesée des petites étoffes', 'occupants partagent formes et effets', 'cabinet_de_pesée_des_petites_étoffes', 'formes', 'effets', 'effets', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:scale:weavepanel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

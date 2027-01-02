"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00492'
SCENE='E00492'
ROW={'origin': 'E00492', 'entrance_id': '100492', 'model': 'Cite11', 'sx': '1.258333343', 'sy': '1.076430559', 'sz': '0.831896536', 'shell_width': '20.938666821', 'shell_depth': '8.518620532', 'ground_storey_height': '3.865462138', 'upper_storey_height': '3.347699039', 'storeys': '3', 'door_width': '2.843833354', 'door_height': '2.951572593', 'door_local_x': '0.000000000', 'threshold_x': '2354.116810760', 'threshold_z': '1394.955244446', 'outward_x': '-0.517280382', 'outward_z': '0.855815989'}
PROFILE=['Remise des époussettes et des outils de dessin', 'Remise des époussettes et des outils de dessin', 'occupants partagent effets et graphique', 'remise_des_époussettes_et_des_outils_de_dessin', 'effets', 'effets', 'graphique', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:duster:slate']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

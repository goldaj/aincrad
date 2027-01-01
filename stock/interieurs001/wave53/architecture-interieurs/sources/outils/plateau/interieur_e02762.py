"""Original non-canonical reserved interior wave53; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02762'
SCENE='E02762'
ROW={'origin': 'E02762', 'entrance_id': '102762', 'model': 'Cite11', 'sx': '0.787777779', 'sy': '1.078881264', 'sz': '1.002586208', 'shell_width': '13.108622239', 'shell_depth': '10.266482773', 'ground_storey_height': '3.874262618', 'upper_storey_height': '3.355320730', 'storeys': '3', 'door_width': '1.780377780', 'door_height': '2.958292425', 'door_local_x': '0.000000000', 'threshold_x': '2180.987613373', 'threshold_z': '1899.775155029', 'outward_x': '-0.493334731', 'outward_z': '0.869839550'}
PROFILE=['Foyer des cuisiniers de confrérie', 'Foyer des cuisiniers de confrérie', 'occupants partagent formes et lettres', 'foyer_des_cuisiniers_de_confrérie', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:breadboard:scale']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

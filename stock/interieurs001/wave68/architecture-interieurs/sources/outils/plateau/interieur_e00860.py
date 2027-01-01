"""Original non-canonical reserved interior wave68; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00860'
SCENE='E00860'
ROW={'origin': 'E00860', 'entrance_id': '100860', 'model': 'Cite7', 'sx': '1.251111099', 'sy': '1.063111544', 'sz': '1.147413810', 'shell_width': '20.818488690', 'shell_depth': '11.749517417', 'ground_storey_height': '3.817633553', 'upper_storey_height': '3.306276901', 'storeys': '3', 'door_width': '2.827511084', 'door_height': '2.915051853', 'door_local_x': '0.000000000', 'threshold_x': '3248.956442261', 'threshold_z': '1504.070834961', 'outward_x': '-0.068711788', 'outward_z': '0.997636552'}
PROFILE=['Remise des aides ménagères du conseil', 'Remise des aides ménagères du conseil', 'occupants partagent effets et formes', 'remise_des_aides_ménagères_du_conseil', 'effets', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'lowcase:duster:rack']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

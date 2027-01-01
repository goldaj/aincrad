"""Original non-canonical reserved interior wave30; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02851'
SCENE='E02851'
ROW={'origin': 'E02851', 'entrance_id': '102851', 'model': 'Cite3', 'sx': '1.437777818', 'sy': '1.088792443', 'sz': '1.144827553', 'shell_width': '23.924622893', 'shell_depth': '11.723034145', 'ground_storey_height': '3.909853664', 'upper_storey_height': '3.386144499', 'storeys': '3', 'door_width': '3.249377869', 'door_height': '2.985468879', 'door_local_x': '0.000000000', 'threshold_x': '2544.339122925', 'threshold_z': '1907.032282715', 'outward_x': '-0.624561348', 'outward_z': '-0.780975751'}
PROFILE=['Maison des herbiers de saison', 'Maison des herbiers de saison', 'occupants partagent herbier et volumes', 'maison_des_herbiers_de_saison', 'herbier', 'effets', 'volumes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:herbariumopen:bookrest']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

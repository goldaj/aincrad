"""Original non-canonical reserved interior wave38; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02515'
SCENE='E02515'
ROW={'origin': 'E02515', 'entrance_id': '102515', 'model': 'Cite7', 'sx': '1.439444381', 'sy': '1.131773114', 'sz': '0.979310340', 'shell_width': '23.952354501', 'shell_depth': '10.028137887', 'ground_storey_height': '4.064197253', 'upper_storey_height': '3.519814385', 'storeys': '3', 'door_width': '3.253144301', 'door_height': '3.103321879', 'door_local_x': '0.000000000', 'threshold_x': '4399.596794891', 'threshold_z': '1854.969863281', 'outward_x': '-0.411514360', 'outward_z': '0.911403276'}
PROFILE=['Atelier des pots pour les veillées', 'Atelier des pots pour les veillées', 'occupants partagent tasses et formes', 'atelier_des_pots_pour_les_veillées', 'tasses', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:bottle:candlestand']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

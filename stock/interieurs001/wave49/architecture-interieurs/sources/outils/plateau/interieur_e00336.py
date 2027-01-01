"""Original non-canonical reserved interior wave49; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00336'
SCENE='E00336'
ROW={'origin': 'E00336', 'entrance_id': '100336', 'model': 'Cite8', 'sx': '1.437222229', 'sy': '1.045485020', 'sz': '0.894827602', 'shell_width': '23.915377883', 'shell_depth': '9.163034649', 'ground_storey_height': '4.003162140', 'upper_storey_height': '3.251458411', 'storeys': '2', 'door_width': '3.248122236', 'door_height': '2.866719924', 'door_local_x': '0.000000000', 'threshold_x': '3119.158990173', 'threshold_z': '1345.047981262', 'outward_x': '0.621831433', 'outward_z': '0.783151115'}
PROFILE=['Foyer des passeurs du soir', 'Foyer des passeurs du soir', 'occupants partagent carte et formes', 'foyer_des_passeurs_du_soir', 'carte', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:bridge:candlestand']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

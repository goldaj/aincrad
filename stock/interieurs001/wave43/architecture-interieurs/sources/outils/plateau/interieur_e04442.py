"""Original non-canonical reserved interior wave43; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04442'
SCENE='E04442'
ROW={'origin': 'E04442', 'entrance_id': '104442', 'model': 'Cite10', 'sx': '1.159444455', 'sy': '1.038892627', 'sz': '1.077586208', 'shell_width': '19.293155734', 'shell_depth': '11.034482771', 'ground_storey_height': '4.187776178', 'upper_storey_height': '3.230956069', 'storeys': '2', 'door_width': '2.620344469', 'door_height': '2.848643583', 'door_local_x': '0.000000000', 'threshold_x': '2430.646568909', 'threshold_z': '2220.586147156', 'outward_x': '0.577572721', 'outward_z': '-0.816339238'}
PROFILE=['Atelier des coffrets de voyage', 'Atelier des coffrets de voyage', 'occupants partagent formes et graphique', 'atelier_des_coffrets_de_voyage', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:memorybox:measure']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02959'
SCENE='E02959'
ROW={'origin': 'E02959', 'entrance_id': '102959', 'model': 'Cite7', 'sx': '0.935555579', 'sy': '1.106255054', 'sz': '0.894827612', 'shell_width': '15.567644841', 'shell_depth': '9.163034750', 'ground_storey_height': '3.972561901', 'upper_storey_height': '3.440453219', 'storeys': '3', 'door_width': '2.114355609', 'door_height': '3.033351359', 'door_local_x': '0.000000000', 'threshold_x': '4152.624638062', 'threshold_z': '1928.149588013', 'outward_x': '0.300039888', 'outward_z': '-0.953926656'}
PROFILE=['Atelier des mesures de consoles de salle de danse', 'Atelier des mesures de consoles de salle de danse', 'occupants partagent formes et lettres', 'atelier_des_mesures_de_consoles_de_salle_de_danse', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'desk:measure:breadboard']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

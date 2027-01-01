"""Original non-canonical reserved interior wave58; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02430'
SCENE='E02430'
ROW={'origin': 'E02430', 'entrance_id': '102430', 'model': 'Cite8', 'sx': '1.331666653', 'sy': '0.996928990', 'sz': '0.969827617', 'shell_width': '22.158933104', 'shell_depth': '9.931034794', 'ground_storey_height': '3.817241102', 'upper_storey_height': '3.100449159', 'storeys': '2', 'door_width': '3.009566636', 'door_height': '2.733579290', 'door_local_x': '0.000000000', 'threshold_x': '1944.153770752', 'threshold_z': '1829.609052429', 'outward_x': '0.655268346', 'outward_z': '-0.755396184'}
PROFILE=['Atelier des mesures de consoles de lecture', 'Atelier des mesures de consoles de lecture', 'occupants partagent formes et lettres', 'atelier_des_mesures_de_consoles_de_lecture', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:measure:bookrest']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

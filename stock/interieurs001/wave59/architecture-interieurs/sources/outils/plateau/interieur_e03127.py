"""Original non-canonical reserved interior wave59; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03127'
SCENE='E03127'
ROW={'origin': 'E03127', 'entrance_id': '103127', 'model': 'Cite8', 'sx': '0.855555570', 'sy': '1.084208250', 'sz': '1.156896574', 'shell_width': '14.236444680', 'shell_depth': '11.846620915', 'ground_storey_height': '4.151433389', 'upper_storey_height': '3.371887658', 'storeys': '2', 'door_width': '1.933555588', 'door_height': '2.972899022', 'door_local_x': '0.000000000', 'threshold_x': '2981.556868553', 'threshold_z': '1961.106650391', 'outward_x': '-0.057912510', 'outward_z': '-0.998321662'}
PROFILE=['Atelier des mesures de consoles de tissage', 'Atelier des mesures de consoles de tissage', 'occupants partagent formes et graphique', 'atelier_des_mesures_de_consoles_de_tissage', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:measure:loom']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

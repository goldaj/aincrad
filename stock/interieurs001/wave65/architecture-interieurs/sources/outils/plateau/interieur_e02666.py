"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02666'
SCENE='E02666'
ROW={'origin': 'E02666', 'entrance_id': '102666', 'model': 'Cite5', 'sx': '0.757222225', 'sy': '1.094973564', 'sz': '0.925862071', 'shell_width': '12.600177822', 'shell_depth': '9.480827604', 'ground_storey_height': '4.091916209', 'upper_storey_height': '3.405367785', 'storeys': '3', 'door_width': '1.711322228', 'door_height': '3.002417513', 'door_local_x': '0.000000000', 'threshold_x': '3027.658596840', 'threshold_z': '1873.771896057', 'outward_x': '-0.072019693', 'outward_z': '-0.997403210'}
PROFILE=['Atelier des mesures de consoles de salle de danse de printemps', 'Atelier des mesures de consoles de salle de danse de printemps', 'occupants partagent formes et lettres', 'atelier_des_mesures_de_consoles_de_salle_de_danse_de_printemps', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'chestdesk:measure:breadboard']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

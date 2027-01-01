"""Original non-canonical reserved interior wave55; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02625'
SCENE='E02625'
ROW={'origin': 'E02625', 'entrance_id': '102625', 'model': 'Cite9', 'sx': '0.856666664', 'sy': '1.112335086', 'sz': '1.251724169', 'shell_width': '14.254933293', 'shell_depth': '12.817655488', 'ground_storey_height': '4.156796216', 'upper_storey_height': '3.459362117', 'storeys': '3', 'door_width': '1.936066661', 'door_height': '3.050022805', 'door_local_x': '0.000000000', 'threshold_x': '3191.702249451', 'threshold_z': '1866.302603760', 'outward_x': '0.626059591', 'outward_z': '-0.779775216'}
PROFILE=['Atelier des mesures de tables de réunion', 'Atelier des mesures de tables de réunion', 'occupants partagent formes et graphique', 'atelier_des_mesures_de_tables_de_réunion', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'pairedplinth:measure:moulding']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

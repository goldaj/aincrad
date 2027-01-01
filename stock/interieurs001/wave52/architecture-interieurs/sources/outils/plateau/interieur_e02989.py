"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02989'
SCENE='E02989'
ROW={'origin': 'E02989', 'entrance_id': '102989', 'model': 'Cite11', 'sx': '1.160555535', 'sy': '1.117111564', 'sz': '1.090517258', 'shell_width': '19.311644107', 'shell_depth': '11.166896722', 'ground_storey_height': '4.011547625', 'upper_storey_height': '3.474216963', 'storeys': '3', 'door_width': '2.622855510', 'door_height': '3.063119908', 'door_local_x': '0.000000000', 'threshold_x': '2972.590019302', 'threshold_z': '1944.738663940', 'outward_x': '0.139691592', 'outward_z': '0.990195061'}
PROFILE=['Atelier des mesures de rampes', 'Atelier des mesures de rampes', 'occupants partagent formes et graphique', 'atelier_des_mesures_de_rampes', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:measure:bridge']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

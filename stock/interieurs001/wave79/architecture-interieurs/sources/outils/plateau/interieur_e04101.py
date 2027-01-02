"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04101'
SCENE='E04101'
ROW={'origin': 'E04101', 'entrance_id': '104101', 'model': 'Cite11', 'sx': '1.313333291', 'sy': '1.131851912', 'sz': '0.942241401', 'shell_width': '21.853865962', 'shell_depth': '9.648551950', 'ground_storey_height': '4.064480214', 'upper_storey_height': '3.520059445', 'storeys': '3', 'door_width': '2.968133238', 'door_height': '3.103537941', 'door_local_x': '0.000000000', 'threshold_x': '2496.423835144', 'threshold_z': '2171.520422668', 'outward_x': '-0.594121070', 'outward_z': '0.804375630'}
PROFILE=['Cabinet de mesure de petits coffrets', 'Cabinet de mesure de petits coffrets', 'occupants partagent formes et graphique', 'cabinet_de_mesure_de_petits_coffrets', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:measure:memorybox']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

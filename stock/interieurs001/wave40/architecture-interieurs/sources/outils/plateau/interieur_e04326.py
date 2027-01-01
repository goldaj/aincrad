"""Original non-canonical reserved interior wave40; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04326'
SCENE='E04326'
ROW={'origin': 'E04326', 'entrance_id': '104326', 'model': 'Cite11', 'sx': '1.201666661', 'sy': '0.992627084', 'sz': '1.215517244', 'shell_width': '19.995733238', 'shell_depth': '12.446896575', 'ground_storey_height': '3.564523860', 'upper_storey_height': '3.087070232', 'storeys': '3', 'door_width': '2.715766654', 'door_height': '2.721783465', 'door_local_x': '0.000000000', 'threshold_x': '2263.870817261', 'threshold_z': '2200.385075073', 'outward_x': '0.631623446', 'outward_z': '-0.775275320'}
PROFILE=['Atelier des fils de couture', 'Atelier des fils de couture', 'occupants partagent formes et graphique', 'atelier_des_fils_de_couture', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:shuttle:weavepanel']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

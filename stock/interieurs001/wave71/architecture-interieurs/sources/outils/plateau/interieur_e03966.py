"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03966'
SCENE='E03966'
ROW={'origin': 'E03966', 'entrance_id': '103966', 'model': 'Cite4', 'sx': '1.002777788', 'sy': '1.058732629', 'sz': '1.263793106', 'shell_width': '16.686222398', 'shell_depth': '12.941241401', 'ground_storey_height': '4.053887236', 'upper_storey_height': '3.292658476', 'storeys': '2', 'door_width': '2.266277802', 'door_height': '2.903044868', 'door_local_x': '0.000000000', 'threshold_x': '2580.842935791', 'threshold_z': '2137.923428955', 'outward_x': '-0.631623453', 'outward_z': '-0.775275315'}
PROFILE=['Atelier des flacons de modèles architecturaux', 'Atelier des flacons de modèles architecturaux', 'occupants partagent formes et graphique', 'atelier_des_flacons_de_modèles_architecturaux', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:bottle:modelarch']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

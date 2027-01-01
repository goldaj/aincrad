"""Original non-canonical reserved interior wave48; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02753'
SCENE='E02753'
ROW={'origin': 'E02753', 'entrance_id': '102753', 'model': 'Cite6', 'sx': '0.719999991', 'sy': '0.947103858', 'sz': '0.842241384', 'shell_width': '11.980799846', 'shell_depth': '8.624551769', 'ground_storey_height': '3.817775652', 'upper_storey_height': '2.945492998', 'storeys': '2', 'door_width': '1.627199979', 'door_height': '2.596958779', 'door_local_x': '0.000000000', 'threshold_x': '3593.587821655', 'threshold_z': '1890.308402710', 'outward_x': '0.430826145', 'outward_z': '-0.902434947'}
PROFILE=['Atelier des tableaux de motifs', 'Atelier des tableaux de motifs', 'occupants partagent graphique et formes', 'atelier_des_tableaux_de_motifs', 'graphique', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'framed:slate:weavepanel']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

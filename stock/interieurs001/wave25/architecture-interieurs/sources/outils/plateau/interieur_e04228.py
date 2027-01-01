"""Original non-canonical reserved interior wave25; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04228'
SCENE='E04228'
ROW={'origin': 'E04228', 'entrance_id': '104228', 'model': 'Cite9', 'sx': '1.443888863', 'sy': '1.079230189', 'sz': '1.141379348', 'shell_width': '24.026310685', 'shell_depth': '11.687724527', 'ground_storey_height': '4.033083218', 'upper_storey_height': '3.356405889', 'storeys': '3', 'door_width': '3.263188831', 'door_height': '2.959249179', 'door_local_x': '0.000000000', 'threshold_x': '4584.154289246', 'threshold_z': '2183.014219360', 'outward_x': '-0.447603044', 'outward_z': '-0.894232361'}
PROFILE=['Atelier des motifs de carreaux', 'Atelier des motifs de carreaux', 'occupants partagent graphique et formes', 'motifs_de_carreaux', 'graphique', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'pairedplinth:tilemodel:slate']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

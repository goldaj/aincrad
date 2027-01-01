"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03542'
SCENE='E03542'
ROW={'origin': 'E03542', 'entrance_id': '103542', 'model': 'Cite9', 'sx': '1.419444474', 'sy': '1.112921596', 'sz': '0.993103470', 'shell_width': '23.619556055', 'shell_depth': '10.169379533', 'ground_storey_height': '4.158988003', 'upper_storey_height': '3.461186162', 'storeys': '3', 'door_width': '3.207944512', 'door_height': '3.051631015', 'door_local_x': '0.000000000', 'threshold_x': '3490.447714233', 'threshold_z': '2047.292458801', 'outward_x': '-0.275805112', 'outward_z': '-0.961213577'}
PROFILE=['Atelier des supports de notices de lecture', 'Atelier des supports de notices de lecture', 'occupants partagent lettres et graphique', 'atelier_des_supports_de_notices_de_lecture', 'lettres', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:rack:quillstand']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

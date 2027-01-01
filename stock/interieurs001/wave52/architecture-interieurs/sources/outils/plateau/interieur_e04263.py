"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04263'
SCENE='E04263'
ROW={'origin': 'E04263', 'entrance_id': '104263', 'model': 'Cite3', 'sx': '0.959444465', 'sy': '1.088472962', 'sz': '1.266379327', 'shell_width': '15.965155906', 'shell_depth': '12.967724307', 'ground_storey_height': '3.908706408', 'upper_storey_height': '3.385150913', 'storeys': '3', 'door_width': '2.168344492', 'door_height': '2.984592863', 'door_local_x': '0.000000000', 'threshold_x': '1854.373321991', 'threshold_z': '2189.357905884', 'outward_x': '-0.324907976', 'outward_z': '-0.945745635'}
PROFILE=['Salle des supports de plaques', 'Salle des supports de plaques', 'occupants partagent formes et graphique', 'salle_des_supports_de_plaques', 'formes', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:moulding:tilemodel']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

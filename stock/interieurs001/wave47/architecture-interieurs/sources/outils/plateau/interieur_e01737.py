"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01737'
SCENE='E01737'
ROW={'origin': 'E01737', 'entrance_id': '101737', 'model': 'Cite8', 'sx': '0.868333319', 'sy': '1.063959360', 'sz': '1.112930991', 'shell_width': '14.449066420', 'shell_depth': '11.396413344', 'ground_storey_height': '4.073900390', 'upper_storey_height': '3.308913610', 'storeys': '2', 'door_width': '1.962433300', 'door_height': '2.917376565', 'door_local_x': '0.000000000', 'threshold_x': '4392.474917145', 'threshold_z': '1704.586672974', 'outward_x': '-0.336109179', 'outward_z': '0.941823030'}
PROFILE=['Salle des essais de flacons', 'Salle des essais de flacons', 'occupants partagent formes et lettres', 'salle_des_essais_de_flacons', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'lowcase:bottle:ledgeropen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

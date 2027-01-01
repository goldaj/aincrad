"""Original non-canonical reserved interior wave56; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04072'
SCENE='E04072'
ROW={'origin': 'E04072', 'entrance_id': '104072', 'model': 'Cite4', 'sx': '1.116666635', 'sy': '1.050252795', 'sz': '0.942241379', 'shell_width': '18.581332814', 'shell_depth': '9.648551720', 'ground_storey_height': '4.021417953', 'upper_storey_height': '3.266286193', 'storeys': '2', 'door_width': '2.523666596', 'door_height': '2.879793164', 'door_local_x': '0.000000000', 'threshold_x': '1869.329720459', 'threshold_z': '2167.243606873', 'outward_x': '0.292204796', 'outward_z': '0.956355769'}
PROFILE=['Atelier des supports de notices de jardin', 'Atelier des supports de notices de jardin', 'occupants partagent lettres et herbier', 'atelier_des_supports_de_notices_de_jardin', 'lettres', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:rack:planter']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

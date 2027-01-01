"""Original non-canonical reserved interior wave57; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00586'
SCENE='E00586'
ROW={'origin': 'E00586', 'entrance_id': '100586', 'model': 'Cite10', 'sx': '1.021666652', 'sy': '0.976174772', 'sz': '1.258620726', 'shell_width': '17.000533096', 'shell_depth': '12.888276229', 'ground_storey_height': '3.934960505', 'upper_storey_height': '3.035903540', 'storeys': '2', 'door_width': '2.308966634', 'door_height': '2.676671224', 'door_local_x': '0.000000000', 'threshold_x': '3976.991708679', 'threshold_z': '1424.789053345', 'outward_x': '-0.528882794', 'outward_z': '0.848694875'}
PROFILE=['Cercle des lecteurs de contes de jardiniers', 'Cercle des lecteurs de contes de jardiniers', 'occupants partagent lettres et herbier', 'cercle_des_lecteurs_de_contes_de_jardiniers', 'lettres', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'bench:bookrest:rake']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

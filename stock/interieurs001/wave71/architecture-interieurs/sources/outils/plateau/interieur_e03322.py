"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03322'
SCENE='E03322'
ROW={'origin': 'E03322', 'entrance_id': '103322', 'model': 'Cite0', 'sx': '1.415555587', 'sy': '1.063552380', 'sz': '1.074137960', 'shell_width': '23.554844974', 'shell_depth': '10.999172715', 'ground_storey_height': '4.072342062', 'upper_storey_height': '3.307647901', 'storeys': '2', 'door_width': '3.199155628', 'door_height': '2.916260625', 'door_local_x': '0.000000000', 'threshold_x': '2111.034203339', 'threshold_z': '1999.185816650', 'outward_x': '0.277146946', 'outward_z': '-0.960827545'}
PROFILE=['Bureau des pesées des livres de cours', 'Bureau des pesées des livres de cours', 'occupants partagent lettres et formes', 'bureau_des_pesées_des_livres_de_cours', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:scale:bookrest']
INDEX=17
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

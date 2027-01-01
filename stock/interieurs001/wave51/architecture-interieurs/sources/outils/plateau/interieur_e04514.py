"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04514'
SCENE='E04514'
ROW={'origin': 'E04514', 'entrance_id': '104514', 'model': 'Cite8', 'sx': '0.821666683', 'sy': '1.008517504', 'sz': '1.215517244', 'shell_width': '13.672533599', 'shell_depth': '12.446896574', 'ground_storey_height': '3.861613522', 'upper_storey_height': '3.136489437', 'storeys': '2', 'door_width': '1.856966703', 'door_height': '2.765354995', 'door_local_x': '0.000000000', 'threshold_x': '3190.073434906', 'threshold_z': '2231.204686890', 'outward_x': '0.305861483', 'outward_z': '-0.952076023'}
PROFILE=['Salle des supports de livres', 'Salle des supports de livres', 'occupants partagent lettres et formes', 'salle_des_supports_de_livres', 'lettres', 'effets', 'formes', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:moulding:bookrest']
INDEX=27
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

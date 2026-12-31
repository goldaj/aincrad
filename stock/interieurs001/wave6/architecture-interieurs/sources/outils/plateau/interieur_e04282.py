"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e04282'
SCENE='E04282'
ROW={'origin': 'E04282', 'entrance_id': '104282', 'model': 'Cite3', 'sx': '0.831666646', 'sy': '1.041767716', 'sz': '1.040517271', 'shell_width': '13.838932984', 'shell_depth': '10.654896852', 'ground_storey_height': '3.740987870', 'upper_storey_height': '3.239897598', 'storeys': '3', 'door_width': '1.879566619', 'door_height': '2.856527078', 'door_local_x': '0.000000000', 'threshold_x': '4473.187503357', 'threshold_z': '2203.774505310', 'outward_x': '-0.381554437', 'outward_z': '0.924346370'}
PROFILE=['Foyer des cahiers de dessin du soir', 'Dessins du soir', 'couple de dessinateurs et lecteurs', 'dessin_soir', 'graphique', 'tables', 'lettres', '613e44', 'c97373', '608257', 'deb5af', '595775', 'atelier']
INDEX=27
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

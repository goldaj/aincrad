"""Original non-canonical reserved interior wave10; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v4 import construire as build,lancer
CLE='l0092'
SCENE='L0092'
ROW={'origin': 'L0092', 'entrance_id': '300092', 'model': 'Logette3', 'sx': '1.330289104', 'sy': '1.056200027', 'sz': '1.311914433', 'shell_width': '12.408936766', 'shell_depth': '8.270308585', 'ground_storey_height': '4.276553911', 'upper_storey_height': '3.497078291', 'storeys': '3', 'door_width': '2.455713687', 'door_height': '3.038687479', 'door_local_x': '0.000000000', 'threshold_x': '2285.407808379', 'threshold_z': '4232.488659966', 'outward_x': '-0.524432108', 'outward_z': '0.851452267'}
PROFILE=['École des chiffres de comptoir', 'Chiffres de comptoir', 'précepteur du calcul de voyage', 'abacus', 'jetons', 'cahiers', 'graphique', '605543', 'a69867', '5c6f86', 'e3dcb6', '6b5475', 'vie']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01506'
SCENE='E01506'
ROW={'origin': 'E01506', 'entrance_id': '101506', 'model': 'Cite11', 'sx': '0.925555547', 'sy': '1.151442409', 'sz': '1.027586206', 'shell_width': '15.401244306', 'shell_depth': '10.522482751', 'ground_storey_height': '4.134829689', 'upper_storey_height': '3.580985891', 'storeys': '3', 'door_width': '2.091755537', 'door_height': '3.157255084', 'door_local_x': '0.000000000', 'threshold_x': '2504.224921417', 'threshold_z': '1659.500357666', 'outward_x': '0.124467403', 'outward_z': '0.992223697'}
PROFILE=['Salle des jeux de toupies des enfants', 'Salle des jeux de toupies des enfants', 'occupants partagent jetons et pions', 'jeux_de_toupies_des_enfants', 'jetons', 'effets', 'pions', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:top:gameboard']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

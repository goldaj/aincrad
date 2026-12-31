"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e04798'
SCENE='E04798'
ROW={'origin': 'E04798', 'entrance_id': '104798', 'model': 'Cite5', 'sx': '1.145555586', 'sy': '1.081327319', 'sz': '0.920689668', 'shell_width': '19.062044947', 'shell_depth': '9.427862199', 'ground_storey_height': '4.040920192', 'upper_storey_height': '3.362927963', 'storeys': '3', 'door_width': '2.588955624', 'door_height': '2.964999509', 'door_local_x': '0.000000000', 'threshold_x': '1857.604583893', 'threshold_z': '2277.181607361', 'outward_x': '-0.359671108', 'outward_z': '-0.933079147'}
PROFILE=['Le foyer des explorateurs en herbe', 'Explorateurs en herbe', 'famille et amis étudiant les itinéraires', 'carte_mur', 'graphique', 'coffres', 'maquettes', '675040', 'af946f', '586c58', 'e1d0b1', '7e5946', 'axes']
INDEX=29
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

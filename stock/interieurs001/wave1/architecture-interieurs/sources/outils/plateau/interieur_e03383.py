"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e03383'
SCENE='E03383'
ROW={'origin': 'E03383', 'entrance_id': '103383', 'model': 'Rue1', 'sx': '1.121111130', 'sy': '1.032904625', 'sz': '1.212931024', 'shell_width': '18.655289210', 'shell_depth': '12.420413689', 'ground_storey_height': '3.862030393', 'upper_storey_height': '3.212333384', 'storeys': '3', 'door_width': '2.083024480', 'door_height': '2.756822444', 'door_local_x': '0.000000000', 'threshold_x': '4238.350444183', 'threshold_z': '2022.667838135', 'outward_x': '-0.386389029', 'outward_z': '0.922335903'}
PROFILE=['Le comptoir des pains partagés', 'Pains partagés', 'boulanger et groupe de voisins', 'table_groupe', 'pain', 'sieges', 'tasses', '72533b', 'c0a177', '758158', 'ede0b9', '9a6e53', 'salon']
INDEX=27
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

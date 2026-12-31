"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e01869'
SCENE='E01869'
ROW={'origin': 'E01869', 'entrance_id': '101869', 'model': 'Rue1', 'sx': '1.344999951', 'sy': '1.027259827', 'sz': '1.170689605', 'shell_width': '22.380799191', 'shell_depth': '11.987861559', 'ground_storey_height': '3.840924492', 'upper_storey_height': '3.194778061', 'storeys': '3', 'door_width': '2.499009910', 'door_height': '2.741756477', 'door_local_x': '0.000000000', 'threshold_x': '3535.130089417', 'threshold_z': '1719.137044678', 'outward_x': '-0.230219603', 'outward_z': '-0.973138703'}
PROFILE=['Boulangerie des biscuits de marche', 'Biscuits de marche', 'boulanger de petits biscuits pour voyageurs', 'fournee_paniers', 'pain', 'rangement', 'boites', '7a4d36', 'caa16d', '98684c', 'f0d7b4', '645744', 'axes']
INDEX=6
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e00633'
SCENE='E00633'
ROW={'origin': 'E00633', 'entrance_id': '100633', 'model': 'Cite7', 'sx': '0.883888889', 'sy': '0.986961305', 'sz': '0.837931048', 'shell_width': '14.707911108', 'shell_depth': '8.580413928', 'ground_storey_height': '3.544178047', 'upper_storey_height': '3.069449659', 'storeys': '3', 'door_width': '1.997588888', 'door_height': '2.706247899', 'door_local_x': '0.000000000', 'threshold_x': '2225.180918579', 'threshold_z': '1430.218800354', 'outward_x': '0.571286716', 'outward_z': '-0.820750564'}
PROFILE=['Foyer des collectionneurs de jetons', 'Collection de jetons', 'famille qui expose des jetons décoratifs', 'jetons_cabinets', 'jetons', 'rangement', 'boites', '58493c', 'a98a68', '754f68', 'e6d9ba', '64776a', 'cabinet']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

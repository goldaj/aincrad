"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e04711'
SCENE='E04711'
ROW={'origin': 'E04711', 'entrance_id': '104711', 'model': 'Rue6', 'sx': '1.081666693', 'sy': '1.108947873', 'sz': '1.220689619', 'shell_width': '17.998933764', 'shell_depth': '12.499861703', 'ground_storey_height': '4.150791889', 'upper_storey_height': '3.448827885', 'storeys': '3', 'door_width': '2.333155056', 'door_height': '2.959781873', 'door_local_x': '0.000000000', 'threshold_x': '1272.271482849', 'threshold_z': '2273.638450928', 'outward_x': '-0.447759090', 'outward_z': '0.894154236'}
PROFILE=['Cabinet des boucles et agrafes', 'Boucles et agrafes', 'artisan en cuivre de parures et attaches', 'boucles_presentoir', 'cles', 'réserve', 'etuis', '444748', '9d8b63', '677b65', 'e2cfad', '895a50', 'cabinet']
INDEX=27
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

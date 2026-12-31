"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e01080'
SCENE='E01080'
ROW={'origin': 'E01080', 'entrance_id': '101080', 'model': 'Cite5', 'sx': '1.024444436', 'sy': '1.058802962', 'sz': '0.922413813', 'shell_width': '17.046755423', 'shell_depth': '9.445517443', 'ground_storey_height': '3.956746670', 'upper_storey_height': '3.292877213', 'storeys': '3', 'door_width': '2.315244426', 'door_height': '2.903237723', 'door_local_x': '0.000000000', 'threshold_x': '4133.352579498', 'threshold_z': '1548.691267395', 'outward_x': '0.453679455', 'outward_z': '-0.891164941'}
PROFILE=['Maison des récits illustrés', 'Récits illustrés', 'illustrateurs bénévoles et lecteurs', 'planche_aquarelle', 'graphique', 'bancs', 'plumes', '785743', 'bb946e', '506b84', 'eccca4', '95685c', 'cabinet']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

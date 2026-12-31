"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e04818'
SCENE='E04818'
ROW={'origin': 'E04818', 'entrance_id': '104818', 'model': 'Rue1', 'sx': '1.030555571', 'sy': '1.085600257', 'sz': '0.887931010', 'shell_width': '17.148444701', 'shell_depth': '9.092413540', 'ground_storey_height': '4.059059361', 'upper_storey_height': '3.376216799', 'storeys': '3', 'door_width': '1.914772251', 'door_height': '2.897467086', 'door_local_x': '0.000000000', 'threshold_x': '1310.112416992', 'threshold_z': '2289.421028442', 'outward_x': '-0.382199626', 'outward_z': '0.924079783'}
PROFILE=['Boulangerie des petits pains tressés', 'Pains tressés', 'boulanger de petits pains décoratifs', 'pain_tresse', 'pain', 'comptoir', 'tasses', '785236', 'c0a16e', '8c684e', 'f1d8b0', '5d664f', 'axes']
INDEX=28
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

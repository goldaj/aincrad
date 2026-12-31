"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0321'
SCENE='L0321'
ROW={'origin': 'L0321', 'entrance_id': '300321', 'model': 'Logette2', 'sx': '1.240492185', 'sy': '1.111600041', 'sz': '1.297354547', 'shell_width': '11.571311104', 'shell_depth': '8.178523062', 'ground_storey_height': '4.500868568', 'upper_storey_height': '3.680507737', 'storeys': '3', 'door_width': '2.289948574', 'door_height': '3.198073319', 'door_local_x': '3.730160001', 'threshold_x': '2253.827195570', 'threshold_z': '3879.159703846', 'outward_x': '-0.538477038', 'outward_z': '0.842640184'}
PROFILE=['Atelier des petits tissus de table', 'Tissus de table', 'artisan de nappes et textiles domestiques', 'tissus_table', 'textile', 'coffres', 'rouleaux', '3c5561', '6893b0', '855a74', 'b6cbe3', '667557', 'atelier']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

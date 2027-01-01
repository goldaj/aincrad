"""Original non-canonical reserved interior wave65; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01517'
SCENE='E01517'
ROW={'origin': 'E01517', 'entrance_id': '101517', 'model': 'Cite11', 'sx': '1.084444404', 'sy': '1.116945267', 'sz': '1.127586250', 'shell_width': '18.045154880', 'shell_depth': '11.546483203', 'ground_storey_height': '4.010950453', 'upper_storey_height': '3.473699780', 'storeys': '3', 'door_width': '2.450844353', 'door_height': '3.062663921', 'door_local_x': '0.000000000', 'threshold_x': '2480.825334930', 'threshold_z': '1650.589560547', 'outward_x': '-0.066622200', 'outward_z': '-0.997778273'}
PROFILE=['Atelier des carreaux de salles de danse de jardin nocturne', 'Atelier des carreaux de salles de danse de jardin nocturne', 'occupants partagent graphique et herbier', 'atelier_des_carreaux_de_salles_de_danse_de_jardin_nocturne', 'graphique', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:tilemodel:planter']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

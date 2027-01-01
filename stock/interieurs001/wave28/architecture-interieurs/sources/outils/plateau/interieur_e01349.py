"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01349'
SCENE='E01349'
ROW={'origin': 'E01349', 'entrance_id': '101349', 'model': 'Cite11', 'sx': '0.743888889', 'sy': '1.059820294', 'sz': '1.008620686', 'shell_width': '12.378311115', 'shell_depth': '10.328275829', 'ground_storey_height': '3.805814677', 'upper_storey_height': '3.296041116', 'storeys': '3', 'door_width': '1.681188889', 'door_height': '2.906027247', 'door_local_x': '0.000000000', 'threshold_x': '1504.260684814', 'threshold_z': '1624.946290283', 'outward_x': '-0.656322444', 'outward_z': '0.754480517'}
PROFILE=['Salle des jeux de toupies peintes', 'Salle des jeux de toupies peintes', 'occupants partagent jetons et graphique', 'salle_des_jeux_de_toupies_peintes', 'jetons', 'effets', 'graphique', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'steppedbench:top:tilemodel']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

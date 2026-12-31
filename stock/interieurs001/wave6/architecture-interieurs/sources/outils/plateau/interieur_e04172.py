"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e04172'
SCENE='E04172'
ROW={'origin': 'E04172', 'entrance_id': '104172', 'model': 'Cite6', 'sx': '0.873888864', 'sy': '0.983458877', 'sz': '1.001724135', 'shell_width': '14.541510699', 'shell_depth': '10.257655138', 'ground_storey_height': '3.964322732', 'upper_storey_height': '3.058557106', 'storeys': '2', 'door_width': '1.974988833', 'door_height': '2.696644240', 'door_local_x': '0.000000000', 'threshold_x': '4289.974388123', 'threshold_z': '2184.786745300', 'outward_x': '-0.410559726', 'outward_z': '0.911833708'}
PROFILE=['Salon des amis des récits de village', 'Récits de village', 'amis qui partagent histoires fictives en groupe', 'recits_village', 'masques', 'banquettes', 'manuscrit', '734959', 'c26e7f', '5f774f', 'deafb3', '575b75', 'theatre']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

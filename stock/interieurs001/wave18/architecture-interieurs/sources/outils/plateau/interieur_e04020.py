"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e04020'
SCENE='E04020'
ROW={'origin': 'E04020', 'entrance_id': '104020', 'model': 'Cite7', 'sx': '1.189444467', 'sy': '1.055507541', 'sz': '0.907758622', 'shell_width': '19.792355927', 'shell_depth': '9.295448292', 'ground_storey_height': '3.790327579', 'upper_storey_height': '3.282628452', 'storeys': '3', 'door_width': '2.688144495', 'door_height': '2.894201677', 'door_local_x': '0.000000000', 'threshold_x': '2051.453527374', 'threshold_z': '2158.954501953', 'outward_x': '0.444009740', 'outward_z': '0.896021959'}
PROFILE=['École des couleurs domestiques', 'École des couleurs domestiques', 'familles étudient décor et échantillons de tissus', 'couleurs_domestiques', 'textile', 'effets', 'formes', '63503c', 'a48764', '6c8390', 'ded9ca', '504033', 'pairedplinth:embroidery:pigmenttray']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

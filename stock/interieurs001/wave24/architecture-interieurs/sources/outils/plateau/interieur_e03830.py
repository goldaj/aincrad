"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03830'
SCENE='E03830'
ROW={'origin': 'E03830', 'entrance_id': '103830', 'model': 'Cite6', 'sx': '1.025555566', 'sy': '1.023308516', 'sz': '1.024137955', 'shell_width': '17.065244618', 'shell_depth': '10.487172659', 'ground_storey_height': '4.124956626', 'upper_storey_height': '3.182489483', 'storeys': '2', 'door_width': '2.317755579', 'door_height': '2.805911950', 'door_local_x': '0.000000000', 'threshold_x': '3158.559224701', 'threshold_z': '2122.570386658', 'outward_x': '-0.318628440', 'outward_z': '0.947879696'}
PROFILE=['Maison des petits plans de promenades', 'Maison des petits plans de promenades', 'habitants imaginent cartes du voisinage', 'plans_promenades', 'carte', 'effets', 'lettres', '735741', 'b18b5f', '927b64', 'e5dcc9', '59422f', 'desk:routeboard:writingcase']
INDEX=22
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

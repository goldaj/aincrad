"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e02542'
SCENE='E02542'
ROW={'origin': 'E02542', 'entrance_id': '102542', 'model': 'Rue5', 'sx': '1.060555544', 'sy': '1.113255739', 'sz': '1.022413770', 'shell_width': '17.647644250', 'shell_depth': '10.469517009', 'ground_storey_height': '4.387340868', 'upper_storey_height': '3.462225349', 'storeys': '2', 'door_width': '1.970512201', 'door_height': '2.971279568', 'door_local_x': '0.000000000', 'threshold_x': '2117.272670288', 'threshold_z': '1858.868312988', 'outward_x': '-0.511443059', 'outward_z': '0.859317170'}
PROFILE=['Le comptoir des fruits de la route', 'Fruits de la route', 'fruitier et voyageurs du quartier', 'exposition', 'fruits', 'etagere', 'tasses', '423c39', '967559', '9d664c', 'e4d3ac', '535b75', 'galerie']
INDEX=19
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

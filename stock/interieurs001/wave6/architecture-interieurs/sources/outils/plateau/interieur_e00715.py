"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e00715'
SCENE='E00715'
ROW={'origin': 'E00715', 'entrance_id': '100715', 'model': 'Cite8', 'sx': '1.211666695', 'sy': '1.096812963', 'sz': '0.938793076', 'shell_width': '20.162133804', 'shell_depth': '9.613241095', 'ground_storey_height': '4.199696837', 'upper_storey_height': '3.411088316', 'storeys': '2', 'door_width': '2.738366731', 'door_height': '3.007461146', 'door_local_x': '0.000000000', 'threshold_x': '2257.282174835', 'threshold_z': '1460.698188477', 'outward_x': '-0.525917053', 'outward_z': '0.850535862'}
PROFILE=['Salon des petites lanternes de garde', 'Lanternes de garde', 'voisins du quartier qui exposent luminaires', 'lanternes_salon', 'lanternes', 'assises', 'tasses', '61603e', 'bdc973', '5f8e8b', 'd1deaf', '75576e', 'cabinet']
INDEX=3
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

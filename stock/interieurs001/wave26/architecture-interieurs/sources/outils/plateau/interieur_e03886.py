"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03886'
SCENE='E03886'
ROW={'origin': 'E03886', 'entrance_id': '103886', 'model': 'Cite11', 'sx': '0.789444421', 'sy': '1.133790255', 'sz': '1.024137944', 'shell_width': '13.136355163', 'shell_depth': '10.487172544', 'ground_storey_height': '4.071440804', 'upper_storey_height': '3.526087692', 'storeys': '3', 'door_width': '1.784144391', 'door_height': '3.108852878', 'door_local_x': '0.000000000', 'threshold_x': '3774.353626480', 'threshold_z': '2123.044813843', 'outward_x': '0.220016478', 'outward_z': '-0.975496156'}
PROFILE=['Salle des petits herbiers de balcons', 'Salle des petits herbiers de balcons', 'occupants partagent herbier et formes', 'petits_herbiers_de_balcons', 'herbier', 'effets', 'formes', '6a5546', 'b29a7d', '8b705c', 'e4d7bf', '503c34', 'chestdesk:planter:herbariumopen']
INDEX=23
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

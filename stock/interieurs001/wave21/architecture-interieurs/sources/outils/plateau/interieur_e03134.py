"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03134'
SCENE='E03134'
ROW={'origin': 'E03134', 'entrance_id': '103134', 'model': 'Cite10', 'sx': '1.084444419', 'sy': '0.992739618', 'sz': '1.140517232', 'shell_width': '18.045155127', 'shell_depth': '11.678896455', 'ground_storey_height': '4.001733399', 'upper_storey_height': '3.087420211', 'storeys': '2', 'door_width': '2.450844386', 'door_height': '2.722092032', 'door_local_x': '0.000000000', 'threshold_x': '1849.102998352', 'threshold_z': '1972.456419678', 'outward_x': '-0.605710690', 'outward_z': '0.795684963'}
PROFILE=['Maison des notes de voyage en ville', 'Maison des notes de voyage en ville', 'habitants consignent itinéraires et avis', 'notes_voyage_ville', 'carte', 'effets', 'lettres', '63503c', 'a48764', '8a815f', 'e5dcc9', '504033', 'steppedbench:routeboard:writingcase']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

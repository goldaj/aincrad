"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00331'
SCENE='E00331'
ROW={'origin': 'E00331', 'entrance_id': '100331', 'model': 'Cite6', 'sx': '1.169444500', 'sy': '1.032906771', 'sz': '1.096551675', 'shell_width': '19.459556480', 'shell_depth': '11.228689149', 'ground_storey_height': '4.163647193', 'upper_storey_height': '3.212340057', 'storeys': '2', 'door_width': '2.642944570', 'door_height': '2.832230365', 'door_local_x': '0.000000000', 'threshold_x': '3229.029569855', 'threshold_z': '1344.780704956', 'outward_x': '-0.302868937', 'outward_z': '0.953032217'}
PROFILE=['Maison des hôtes et joueurs', 'Maison des hôtes et joueurs', 'foyer partage jeux sans pari et collations', 'hotes_joueurs', 'jetons', 'effets', 'tasses', '574b41', '988776', '65766c', 'e8e0d2', '463b33', 'steppedbench:gameboard:breadboard']
INDEX=2
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e00809'
SCENE='E00809'
ROW={'origin': 'E00809', 'entrance_id': '100809', 'model': 'Cite8', 'sx': '0.868333320', 'sy': '1.064772367', 'sz': '1.112931021', 'shell_width': '14.449066447', 'shell_depth': '11.396413657', 'ground_storey_height': '4.077013395', 'upper_storey_height': '3.311442063', 'storeys': '2', 'door_width': '1.962433304', 'door_height': '2.919605832', 'door_local_x': '0.000000000', 'threshold_x': '2404.548100281', 'threshold_z': '1489.586723328', 'outward_x': '-0.563670231', 'outward_z': '0.825999921'}
PROFILE=['Cercle du fil et de la couleur', 'Cercle du fil et de la couleur', 'apprentis échangent échantillons de tissus', 'fil_couleur', 'textile', 'effets', 'formes', '735741', 'b18b5f', '6f728a', 'ded9ca', '59422f', 'lowcase:embroidery:pigmenttray']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

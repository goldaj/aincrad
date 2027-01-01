"""Original non-canonical reserved interior wave22; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v17 import construire as build,lancer
CLE='e04449'
SCENE='E04449'
ROW={'origin': 'E04449', 'entrance_id': '104449', 'model': 'Cite8', 'sx': '1.392222189', 'sy': '1.039487600', 'sz': '0.987068951', 'shell_width': '23.166577223', 'shell_depth': '10.107586056', 'ground_storey_height': '3.980198022', 'upper_storey_height': '3.232806437', 'storeys': '2', 'door_width': '3.146422147', 'door_height': '2.850275000', 'door_local_x': '0.000000000', 'threshold_x': '4406.788217621', 'threshold_z': '2231.233132324', 'outward_x': '-0.316973622', 'outward_z': '0.948434354'}
PROFILE=['Cercle des petits dessins de places', 'Cercle des petits dessins de places', 'habitants imaginent des aménagements civils', 'dessins_places', 'carte', 'effets', 'maquette', '6a5546', 'ac9674', '927b64', 'e8e0d2', '554437', 'framed:routeboard:modelarch']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

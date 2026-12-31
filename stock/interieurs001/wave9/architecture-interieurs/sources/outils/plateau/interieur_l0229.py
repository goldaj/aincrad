"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0229'
SCENE='L0229'
ROW={'origin': 'L0229', 'entrance_id': '300229', 'model': 'Logette5', 'sx': '1.274058511', 'sy': '1.062199950', 'sz': '1.303231697', 'shell_width': '11.884417790', 'shell_depth': '8.215572618', 'ground_storey_height': '4.300847598', 'upper_storey_height': '3.516944035', 'storeys': '2', 'door_width': '2.351912011', 'door_height': '3.055949257', 'door_local_x': '3.831093942', 'threshold_x': '2135.961125457', 'threshold_z': '3009.695056866', 'outward_x': '-0.944376224', 'outward_z': '-0.328867068'}
PROFILE=['Logette : Râteaux de jardin', 'Râteaux de jardin', 'artisan voisin spécialisé en râteaux de jardin', 'rake', 'formes', 'réserve', 'pots', '446656', '6cad8f', 'a16a9d', 'b6e3d1', '756354', 'atelier']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

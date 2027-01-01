"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e03357'
SCENE='E03357'
ROW={'origin': 'E03357', 'entrance_id': '103357', 'model': 'Cite3', 'sx': '1.192777758', 'sy': '1.079238892', 'sz': '0.943965498', 'shell_width': '19.847821886', 'shell_depth': '9.666206704', 'ground_storey_height': '3.875546860', 'upper_storey_height': '3.356432953', 'storeys': '3', 'door_width': '2.695677732', 'door_height': '2.959273041', 'door_local_x': '0.000000000', 'threshold_x': '4716.287028656', 'threshold_z': '2016.339836426', 'outward_x': '0.456632163', 'outward_z': '0.889655589'}
PROFILE=['Maison des collections de boîtes', 'Maison des collections de boîtes', 'menuisiers préparent boîtes de tri et rangement', 'collecte_boites', 'boites', 'effets', 'formes', '735741', 'b18b5f', '6f728a', 'e3dac6', '59422f', 'shelf:seedbox:clasp']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

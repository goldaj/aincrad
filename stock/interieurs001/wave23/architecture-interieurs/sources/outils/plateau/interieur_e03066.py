"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03066'
SCENE='E03066'
ROW={'origin': 'E03066', 'entrance_id': '103066', 'model': 'Cite8', 'sx': '0.848333343', 'sy': '0.995673835', 'sz': '1.261206893', 'shell_width': '14.116266833', 'shell_depth': '12.914758589', 'ground_storey_height': '3.812435115', 'upper_storey_height': '3.096545628', 'storeys': '2', 'door_width': '1.917233356', 'door_height': '2.730137656', 'door_local_x': '0.000000000', 'threshold_x': '3179.697747498', 'threshold_z': '1959.508646851', 'outward_x': '-0.543906945', 'outward_z': '0.839145539'}
PROFILE=['Cercle des boîtes et notes', 'Cercle des boîtes et notes', 'voisins classent objets personnels et lettres', 'boites_notes', 'souvenirs', 'effets', 'lettres', '594739', '9b826b', '8b6656', 'ded9ca', '44372c', 'lowcase:memorybox:writingcase']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

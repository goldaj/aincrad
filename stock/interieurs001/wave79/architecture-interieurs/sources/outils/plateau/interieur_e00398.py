"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00398'
SCENE='E00398'
ROW={'origin': 'E00398', 'entrance_id': '100398', 'model': 'Cite11', 'sx': '1.021111135', 'sy': '1.053791165', 'sz': '1.131896567', 'shell_width': '16.991289290', 'shell_depth': '11.590620849', 'ground_storey_height': '3.784164075', 'upper_storey_height': '3.277290524', 'storeys': '3', 'door_width': '2.307711166', 'door_height': '2.889495375', 'door_local_x': '0.000000000', 'threshold_x': '3461.433439941', 'threshold_z': '1356.070470276', 'outward_x': '0.528586508', 'outward_z': '-0.848879440'}
PROFILE=['Maison des jeux tournoyants en herbier', 'Maison des jeux tournoyants en herbier', 'occupants partagent jetons et herbier', 'maison_des_jeux_tournoyants_en_herbier', 'jetons', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:top:herbariumopen']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

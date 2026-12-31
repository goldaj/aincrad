"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0393'
SCENE='L0393'
ROW={'origin': 'L0393', 'entrance_id': '300393', 'model': 'Logette3', 'sx': '1.242237551', 'sy': '0.964299977', 'sz': '1.224240421', 'shell_width': '11.587591872', 'shell_depth': '7.717611614', 'ground_storey_height': '3.904450606', 'upper_storey_height': '3.192797223', 'storeys': '3', 'door_width': '2.293170518', 'door_height': '2.774291033', 'door_local_x': '0.000000000', 'threshold_x': '3159.096216432', 'threshold_z': '4372.860634563', 'outward_x': '-0.008028607', 'outward_z': '0.999967770'}
PROFILE=['Foyer des tissus d’héritage', 'Foyer des tissus d’héritage', 'habitant conserve étoffes et motifs anciens', 'heritage_cloth', 'textile', 'effets', 'volumes', '5b3e4f', 'a85e7b', '5e8a79', 'e3b6ca', '516473', 'vie']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

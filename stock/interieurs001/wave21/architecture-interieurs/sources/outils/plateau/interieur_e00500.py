"""Original non-canonical reserved interior wave21; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00500'
SCENE='E00500'
ROW={'origin': 'E00500', 'entrance_id': '100500', 'model': 'Cite0', 'sx': '1.182222209', 'sy': '0.930734813', 'sz': '1.231896509', 'shell_width': '19.672177551', 'shell_depth': '12.614620248', 'ground_storey_height': '3.563783600', 'upper_storey_height': '2.894585269', 'storeys': '2', 'door_width': '2.671822191', 'door_height': '2.552074858', 'door_local_x': '0.000000000', 'threshold_x': '1835.455346680', 'threshold_z': '1388.059468994', 'outward_x': '-0.549314547', 'outward_z': '-0.835615658'}
PROFILE=['Maison des guides des petits chemins', 'Maison des guides des petits chemins', 'voisins tracent itinéraires ordinaires imaginaires', 'guides_petits_chemins', 'carte', 'effets', 'lettres', '574b41', '988776', '927b64', 'e8e0d2', '463b33', 'framed:routeboard:ledgeropen']
INDEX=3
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

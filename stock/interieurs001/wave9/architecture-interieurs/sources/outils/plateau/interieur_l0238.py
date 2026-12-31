"""Original non-canonical reserved interior wave9; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v3 import construire as build,lancer
CLE='l0238'
SCENE='L0238'
ROW={'origin': 'L0238', 'entrance_id': '300238', 'model': 'Logette5', 'sx': '1.292324325', 'sy': '0.988399982', 'sz': '1.282805300', 'shell_width': '12.054801302', 'shell_depth': '8.086804608', 'ground_storey_height': '4.002031529', 'upper_storey_height': '3.272592342', 'storeys': '2', 'door_width': '2.385630704', 'door_height': '2.843626750', 'door_local_x': '3.886019245', 'threshold_x': '2237.042384332', 'threshold_z': '3872.238952139', 'outward_x': '-0.537004957', 'outward_z': '0.843579087'}
PROFILE=['Logette : Bouteilles à bouchons', 'Bouteilles à bouchons', 'artisan voisin spécialisé en bouteilles à bouchons', 'bottle', 'pots', 'réserve', 'tasses', '4a6f65', '70b5a5', '734c68', 'b6e3db', '756a54', 'atelier']
INDEX=10
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

"""Original non-canonical reserved interior wave19; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v13 import construire as build,lancer
CLE='l1405'
SCENE='L1405'
ROW={'origin': 'L1405', 'entrance_id': '301405', 'model': 'Logette1', 'sx': '1.155487156', 'sy': '0.985800028', 'sz': '1.204371710', 'shell_width': '10.778384193', 'shell_depth': '7.592359259', 'ground_storey_height': '3.991504313', 'upper_storey_height': '3.263983892', 'storeys': '2', 'door_width': '2.133029290', 'door_height': '2.836146680', 'door_local_x': '-3.474549879', 'threshold_x': '2394.801860949', 'threshold_z': '4064.979487055', 'outward_x': '-0.131616656', 'outward_z': '-0.991300689'}
PROFILE=['Foyer des motifs de laine', 'Foyer des motifs de laine', 'artisan prépare petites tresses textiles', 'motifs_laine', 'textile', 'effets', 'cordes', '594739', '9b826b', '6d795e', 'e8e0d2', '44372c', 'bench:braidframe:embroidery']
INDEX=18
NARROW=True
EXTENSION=True
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

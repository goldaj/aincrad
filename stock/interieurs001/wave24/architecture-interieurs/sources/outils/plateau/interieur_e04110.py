"""Original non-canonical reserved interior wave24; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04110'
SCENE='E04110'
ROW={'origin': 'E04110', 'entrance_id': '104110', 'model': 'Cite0', 'sx': '1.274999976', 'sy': '1.065931320', 'sz': '1.224137878', 'shell_width': '21.215999594', 'shell_depth': '12.535171870', 'ground_storey_height': '4.081451025', 'upper_storey_height': '3.315046406', 'storeys': '2', 'door_width': '2.881499945', 'door_height': '2.922783680', 'door_local_x': '0.000000000', 'threshold_x': '1714.363202362', 'threshold_z': '2175.085324707', 'outward_x': '0.306858321', 'outward_z': '0.951755205'}
PROFILE=['Salle des livres de jardin', 'Salle des livres de jardin', 'voisins lecteurs gardent notes et plantes séchées', 'livres_jardin', 'volumes', 'effets', 'herbier', '6a5546', 'ac9674', '87697e', 'ded9ca', '554437', 'framed:herbariumopen:ledgeropen']
INDEX=24
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

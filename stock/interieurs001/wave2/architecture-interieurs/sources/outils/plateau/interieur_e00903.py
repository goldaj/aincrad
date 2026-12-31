"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e00903'
SCENE='E00903'
ROW={'origin': 'E00903', 'entrance_id': '100903', 'model': 'Cite2', 'sx': '1.075000019', 'sy': '1.025436282', 'sz': '1.101724161', 'shell_width': '17.888000310', 'shell_depth': '11.281655404', 'ground_storey_height': '4.133533653', 'upper_storey_height': '3.189106838', 'storeys': '2', 'door_width': '2.429500042', 'door_height': '2.811746286', 'door_local_x': '0.000000000', 'threshold_x': '2748.379285583', 'threshold_z': '1514.823016968', 'outward_x': '0.478538627', 'outward_z': '0.878066502'}
PROFILE=['Cercle des jardiniers de toiture', 'Jardiniers de toiture', 'voisins qui partagent des graines et plantes', 'jardin_table', 'herbier', 'rangement', 'pots', '4e5541', '8fa169', '526e61', 'd9d7bb', '82644c', 'atelier']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

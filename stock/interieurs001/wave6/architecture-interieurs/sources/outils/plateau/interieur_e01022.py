"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e01022'
SCENE='E01022'
ROW={'origin': 'E01022', 'entrance_id': '101022', 'model': 'Cite3', 'sx': '1.233888875', 'sy': '0.936105549', 'sz': '0.912068936', 'shell_width': '20.531910881', 'shell_depth': '9.339585900', 'ground_storey_height': '3.361555028', 'upper_storey_height': '2.911288258', 'storeys': '3', 'door_width': '2.788588858', 'door_height': '2.566801416', 'door_local_x': '0.000000000', 'threshold_x': '4153.821309967', 'threshold_z': '1534.888859558', 'outward_x': '0.512042861', 'outward_z': '-0.858959899'}
PROFILE=['Foyer des jeux de cartes figuratives', 'Cartes figuratives', 'familles qui jouent avec cartes de motifs abstraits', 'cartes_figuratives', 'lettres', 'banquettes', 'jetons', '637349', '8eba6a', '485f6b', 'bfdeaf', '755762', 'salon']
INDEX=5
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

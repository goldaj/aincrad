"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e04077'
SCENE='E04077'
ROW={'origin': 'E04077', 'entrance_id': '104077', 'model': 'Rue7', 'sx': '1.021666683', 'sy': '1.003446341', 'sz': '0.993965520', 'shell_width': '17.000533599', 'shell_depth': '10.178206925', 'ground_storey_height': '4.128178245', 'upper_storey_height': '3.120718119', 'storeys': '2', 'door_width': '1.898256696', 'door_height': '2.678198283', 'door_local_x': '0.000000000', 'threshold_x': '859.430751953', 'threshold_z': '2159.469877319', 'outward_x': '-0.550043555', 'outward_z': '-0.835135970'}
PROFILE=['Épicerie des petits mélanges de table', 'Mélanges de table', 'marchand d’épices de table et échantillons', 'epices_demi_lune', 'fioles', 'comptoir', 'pots', '6e503d', 'b28d66', '906958', 'e8d9b6', '637953', 'axes']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

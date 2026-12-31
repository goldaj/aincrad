"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v2 import construire as build,lancer
CLE='e00289'
SCENE='E00289'
ROW={'origin': 'E00289', 'entrance_id': '100289', 'model': 'Rue3', 'sx': '1.208888907', 'sy': '0.942947149', 'sz': '1.181034463', 'shell_width': '20.115911407', 'shell_depth': '12.093792901', 'ground_storey_height': '3.635061260', 'upper_storey_height': '2.932565634', 'storeys': '3', 'door_width': '2.246115589', 'door_height': '2.516725941', 'door_local_x': '0.000000000', 'threshold_x': '2879.863505859', 'threshold_z': '1319.613327942', 'outward_x': '-0.627827219', 'outward_z': '-0.778352737'}
PROFILE=['Poterie des bonbonnières de quartier', 'Bonbonnières', 'potier de petits récipients et bols', 'gradin_pots', 'pots', 'étagères', 'fioles', '634a3c', 'c1a17f', '687b70', 'ded6b4', '8a6351', 'galerie']
INDEX=0
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

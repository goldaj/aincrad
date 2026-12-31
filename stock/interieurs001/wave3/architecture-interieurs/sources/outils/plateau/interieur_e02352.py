"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e02352'
SCENE='E02352'
ROW={'origin': 'E02352', 'entrance_id': '102352', 'model': 'Rue3', 'sx': '1.343888919', 'sy': '1.073380232', 'sz': '1.127586216', 'shell_width': '22.362311620', 'shell_depth': '11.546482848', 'ground_storey_height': '4.137880794', 'upper_storey_height': '3.338212521', 'storeys': '3', 'door_width': '2.496945612', 'door_height': '2.864851839', 'door_local_x': '0.000000000', 'threshold_x': '2102.770912476', 'threshold_z': '1824.585894775', 'outward_x': '-0.554118202', 'outward_z': '0.832437997'}
PROFILE=['Poterie des amphores de décoration', 'Amphores de décoration', "potier d'amphores et coupes décoratives", 'amphores_colonnes', 'pots', 'réserve', 'tasses', '745849', 'c1a17f', '758981', 'e8d9cb', '986c57', 'galerie']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e03038'
SCENE='E03038'
ROW={'origin': 'E03038', 'entrance_id': '103038', 'model': 'Rue7', 'sx': '0.690555572', 'sy': '0.985735774', 'sz': '1.217241341', 'shell_width': '11.490844723', 'shell_depth': '12.464551327', 'ground_storey_height': '4.055316974', 'upper_storey_height': '3.065638257', 'storeys': '2', 'door_width': '1.283052253', 'door_height': '2.630928781', 'door_local_x': '0.000000000', 'threshold_x': '4493.276038055', 'threshold_z': '1942.138139038', 'outward_x': '0.365201759', 'outward_z': '-0.930928394'}
PROFILE=['Comptoir des plantes et épices', 'Plantes et épices', 'vendeur d’épices et herbier décoratif', 'specimens', 'herbier', 'etagere', 'fioles', '675940', 'b89f68', '687c56', 'd9d4b8', '8d6548', 'cabinet']
INDEX=8
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00202'
SCENE='E00202'
ROW={'origin': 'E00202', 'entrance_id': '100202', 'model': 'Cite5', 'sx': '0.820555572', 'sy': '0.993906081', 'sz': '1.047413776', 'shell_width': '13.654044711', 'shell_depth': '10.725517066', 'ground_storey_height': '3.714227024', 'upper_storey_height': '3.091047911', 'storeys': '3', 'door_width': '1.854455592', 'door_height': '2.725290473', 'door_local_x': '0.000000000', 'threshold_x': '3302.735021973', 'threshold_z': '1288.172170715', 'outward_x': '0.372015955', 'outward_z': '-0.928226335'}
PROFILE=['Maison des clochettes et lettres', 'Maison des clochettes et lettres', 'occupants partagent lettres et formes', 'maison_des_clochettes_et_lettres', 'lettres', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:bell:quillstand']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

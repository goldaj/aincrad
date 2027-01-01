"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01502'
SCENE='E01502'
ROW={'origin': 'E01502', 'entrance_id': '101502', 'model': 'Cite6', 'sx': '1.350000041', 'sy': '1.034002542', 'sz': '0.916379298', 'shell_width': '22.464000682', 'shell_depth': '9.383724007', 'ground_storey_height': '4.168064249', 'upper_storey_height': '3.215747907', 'storeys': '2', 'door_width': '3.051000093', 'door_height': '2.835234972', 'door_local_x': '0.000000000', 'threshold_x': '3935.223616486', 'threshold_z': '1649.447523499', 'outward_x': '0.542148247', 'outward_z': '-0.840282856'}
PROFILE=['Atelier des plaques de porte', 'Atelier des plaques de porte', 'occupants partagent graphique et formes', 'atelier_des_plaques_de_porte', 'graphique', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'pairedplinth:tilemodel:moulding']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

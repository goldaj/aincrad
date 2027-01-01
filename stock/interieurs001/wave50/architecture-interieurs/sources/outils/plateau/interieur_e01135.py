"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01135'
SCENE='E01135'
ROW={'origin': 'E01135', 'entrance_id': '101135', 'model': 'Cite8', 'sx': '0.880555585', 'sy': '1.008534074', 'sz': '1.099137941', 'shell_width': '14.652444937', 'shell_depth': '11.255172512', 'ground_storey_height': '3.861676969', 'upper_storey_height': '3.136540970', 'storeys': '2', 'door_width': '1.990055623', 'door_height': '2.765400430', 'door_local_x': '0.000000000', 'threshold_x': '1961.855526123', 'threshold_z': '1572.303833618', 'outward_x': '-0.551645865', 'outward_z': '0.834078437'}
PROFILE=['Atelier des plaques de lettrines', 'Atelier des plaques de lettrines', 'occupants partagent graphique et lettres', 'atelier_des_plaques_de_lettrines', 'graphique', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:tilemodel:quillstand']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

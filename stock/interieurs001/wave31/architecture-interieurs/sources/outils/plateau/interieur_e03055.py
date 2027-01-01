"""Original non-canonical reserved interior wave31; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03055'
SCENE='E03055'
ROW={'origin': 'E03055', 'entrance_id': '103055', 'model': 'Cite10', 'sx': '1.205000010', 'sy': '1.009102225', 'sz': '1.183620670', 'shell_width': '20.051200165', 'shell_depth': '12.120275663', 'ground_storey_height': '4.067691070', 'upper_storey_height': '3.138307921', 'storeys': '2', 'door_width': '2.723300022', 'door_height': '2.766958302', 'door_local_x': '0.000000000', 'threshold_x': '2573.858261108', 'threshold_z': '1947.215187683', 'outward_x': '-0.615798977', 'outward_z': '-0.787903306'}
PROFILE=['Cercle des modèles de jarres', 'Cercle des modèles de jarres', 'occupants partagent maquette et formes', 'cercle_des_modèles_de_jarres', 'maquette', 'effets', 'formes', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'pairedplinth:bottle:modelarch']
INDEX=15
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave32; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01888'
SCENE='E01888'
ROW={'origin': 'E01888', 'entrance_id': '101888', 'model': 'Cite4', 'sx': '1.394444396', 'sy': '1.034087539', 'sz': '0.978448254', 'shell_width': '23.203554757', 'shell_depth': '10.019310117', 'ground_storey_height': '3.959521186', 'upper_storey_height': '3.216012245', 'storeys': '2', 'door_width': '3.151444336', 'door_height': '2.835468031', 'door_local_x': '0.000000000', 'threshold_x': '3347.956965714', 'threshold_z': '1733.400347595', 'outward_x': '0.216950772', 'outward_z': '0.976182546'}
PROFILE=['Cercle des claies en maquette', 'Cercle des claies en maquette', 'occupants partagent textile et maquette', 'cercle_des_claies_en_maquette', 'textile', 'effets', 'maquette', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:braidframe:modelarch']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

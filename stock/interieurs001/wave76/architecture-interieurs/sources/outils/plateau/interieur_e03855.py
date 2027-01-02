"""Original non-canonical reserved interior wave76; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03855'
SCENE='E03855'
ROW={'origin': 'E03855', 'entrance_id': '103855', 'model': 'Cite3', 'sx': '1.114444428', 'sy': '0.986172438', 'sz': '1.244827560', 'shell_width': '18.544355288', 'shell_depth': '12.747034213', 'ground_storey_height': '3.541345224', 'upper_storey_height': '3.066996281', 'storeys': '3', 'door_width': '2.518644408', 'door_height': '2.704084824', 'door_local_x': '0.000000000', 'threshold_x': '3388.693723907', 'threshold_z': '2129.717266235', 'outward_x': '-0.258313258', 'outward_z': '0.966061210'}
PROFILE=['Salle des modèles de ponts pour lecteurs', 'Salle des modèles de ponts pour lecteurs', 'occupants partagent carte et lettres', 'salle_des_modèles_de_ponts_pour_lecteurs', 'carte', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:bridge:ledgeropen']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

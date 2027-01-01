"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01787'
SCENE='E01787'
ROW={'origin': 'E01787', 'entrance_id': '101787', 'model': 'Cite6', 'sx': '0.755555556', 'sy': '1.002467275', 'sz': '1.257758621', 'shell_width': '12.572444453', 'shell_depth': '12.879448282', 'ground_storey_height': '4.040945584', 'upper_storey_height': '3.117673224', 'storeys': '2', 'door_width': '1.707555557', 'door_height': '2.748765267', 'door_local_x': '0.000000000', 'threshold_x': '1475.203493958', 'threshold_z': '1703.016082764', 'outward_x': '0.621694751', 'outward_z': '-0.783259623'}
PROFILE=["Atelier des fioles d'herbes", "Atelier des fioles d'herbes", 'occupants partagent formes et herbier', "atelier_des_fioles_d'herbes", 'formes', 'effets', 'herbier', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:bottle:herbariumopen']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

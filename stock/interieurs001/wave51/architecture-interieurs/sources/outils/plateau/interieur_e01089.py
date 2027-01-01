"""Original non-canonical reserved interior wave51; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01089'
SCENE='E01089'
ROW={'origin': 'E01089', 'entrance_id': '101089', 'model': 'Cite5', 'sx': '1.191666633', 'sy': '1.117172360', 'sz': '1.117241415', 'shell_width': '19.829332776', 'shell_depth': '11.440552090', 'ground_storey_height': '4.174873111', 'upper_storey_height': '3.474406041', 'storeys': '3', 'door_width': '2.693166591', 'door_height': '3.063286612', 'door_local_x': '0.000000000', 'threshold_x': '3686.026344299', 'threshold_z': '1549.766254272', 'outward_x': '0.182921933', 'outward_z': '-0.983127442'}
PROFILE=['Maison des organisateurs de veillée', 'Maison des organisateurs de veillée', 'occupants partagent formes et lettres', 'maison_des_organisateurs_de_veillée', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:bell:ledgeropen']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

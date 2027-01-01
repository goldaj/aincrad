"""Original non-canonical reserved interior wave73; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03565'
SCENE='E03565'
ROW={'origin': 'E03565', 'entrance_id': '103565', 'model': 'Cite0', 'sx': '0.883333348', 'sy': '1.006381154', 'sz': '1.195689616', 'shell_width': '14.698666919', 'shell_depth': '12.243861673', 'ground_storey_height': '3.853433439', 'upper_storey_height': '3.129845389', 'storeys': '2', 'door_width': '1.996333368', 'door_height': '2.759497124', 'door_local_x': '0.000000000', 'threshold_x': '4475.994903259', 'threshold_z': '2052.156809692', 'outward_x': '0.379779096', 'outward_z': '-0.925077207'}
PROFILE=['Salle des jeux avec toupies et tablettes', 'Salle des jeux avec toupies et tablettes', 'occupants partagent jetons et graphique', 'salle_des_jeux_avec_toupies_et_tablettes', 'jetons', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'lowcase:top:slate']
INDEX=21
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

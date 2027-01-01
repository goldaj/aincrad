"""Original non-canonical reserved interior wave42; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03258'
SCENE='E03258'
ROW={'origin': 'E03258', 'entrance_id': '103258', 'model': 'Cite4', 'sx': '0.764444434', 'sy': '0.990001738', 'sz': '0.919827562', 'shell_width': '12.720355376', 'shell_depth': '9.419034238', 'ground_storey_height': '3.790716655', 'upper_storey_height': '3.078905405', 'storeys': '2', 'door_width': '1.727644420', 'door_height': '2.714584766', 'door_local_x': '0.000000000', 'threshold_x': '1059.692482700', 'threshold_z': '1987.866172791', 'outward_x': '0.049372739', 'outward_z': '-0.998780423'}
PROFILE=['Maison des herbiers de guérisseurs', 'Maison des herbiers de guérisseurs', 'occupants partagent herbier et lettres', 'maison_des_herbiers_de_guérisseurs', 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:herbariumopen:bottle']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

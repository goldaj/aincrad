"""Original non-canonical reserved interior wave77; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04517'
SCENE='E04517'
ROW={'origin': 'E04517', 'entrance_id': '104517', 'model': 'Cite3', 'sx': '1.110000014', 'sy': '1.098391175', 'sz': '1.105172415', 'shell_width': '18.470400232', 'shell_depth': '11.316965527', 'ground_storey_height': '3.944322710', 'upper_storey_height': '3.415996555', 'storeys': '3', 'door_width': '2.508600031', 'door_height': '3.011788603', 'door_local_x': '0.000000000', 'threshold_x': '3033.924060364', 'threshold_z': '2232.033472290', 'outward_x': '0.237516344', 'outward_z': '-0.971383542'}
PROFILE=['Salle des plans de passerelles à encriers', 'Salle des plans de passerelles à encriers', 'occupants partagent carte et lettres', 'salle_des_plans_de_passerelles_à_encriers', 'carte', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:bridge:quillstand']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

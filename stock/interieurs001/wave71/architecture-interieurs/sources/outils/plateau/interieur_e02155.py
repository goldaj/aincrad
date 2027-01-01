"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02155'
SCENE='E02155'
ROW={'origin': 'E02155', 'entrance_id': '102155', 'model': 'Cite0', 'sx': '0.751111110', 'sy': '0.970585406', 'sz': '1.141379329', 'shell_width': '12.498488867', 'shell_depth': '11.687724333', 'ground_storey_height': '3.716371519', 'upper_storey_height': '3.018520612', 'storeys': '2', 'door_width': '1.697511108', 'door_height': '2.661345183', 'door_local_x': '0.000000000', 'threshold_x': '3115.420384521', 'threshold_z': '1787.482382507', 'outward_x': '-0.667312734', 'outward_z': '0.744777628'}
PROFILE=['Foyer des toupies pour lecteurs apprentis', 'Foyer des toupies pour lecteurs apprentis', 'occupants partagent jetons et lettres', 'foyer_des_toupies_pour_lecteurs_apprentis', 'jetons', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'desk:top:quillstand']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

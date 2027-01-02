"""Original non-canonical reserved interior wave80; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01071'
SCENE='E01071'
ROW={'origin': 'E01071', 'entrance_id': '101071', 'model': 'Cite9', 'sx': '1.375555587', 'sy': '1.023409128', 'sz': '1.050000020', 'shell_width': '22.889244966', 'shell_depth': '10.752000204', 'ground_storey_height': '3.824479912', 'upper_storey_height': '3.182802389', 'storeys': '3', 'door_width': '3.108755626', 'door_height': '2.806187829', 'door_local_x': '0.000000000', 'threshold_x': '4039.900044708', 'threshold_z': '1555.444718933', 'outward_x': '-0.463141353', 'outward_z': '0.886284428'}
PROFILE=['Atelier des navettes à relevés écrits de fils', 'Atelier des navettes à relevés écrits de fils', 'occupants partagent formes et lettres', 'atelier_des_navettes_à_relevés_écrits_de_fils', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:shuttle:bookrest']
INDEX=6
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

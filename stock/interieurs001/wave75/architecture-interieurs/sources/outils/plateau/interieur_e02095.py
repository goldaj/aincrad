"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02095'
SCENE='E02095'
ROW={'origin': 'E02095', 'entrance_id': '102095', 'model': 'Cite3', 'sx': '0.844999976', 'sy': '1.062700391', 'sz': '0.866379315', 'shell_width': '14.060799598', 'shell_depth': '8.871724187', 'ground_storey_height': '3.816157103', 'upper_storey_height': '3.304998215', 'storeys': '3', 'door_width': '1.909699945', 'door_height': '2.913924472', 'door_local_x': '0.000000000', 'threshold_x': '4102.645302582', 'threshold_z': '1776.912832642', 'outward_x': '-0.224270771', 'outward_z': '0.974526871'}
PROFILE=["Maison des architectes de jardins d'hiver", "Maison des architectes de jardins d'hiver", 'occupants partagent formes et herbier', "maison_des_architectes_de_jardins_d'hiver", 'formes', 'effets', 'herbier', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'shelf:modelarch:herbariumopen']
INDEX=12
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

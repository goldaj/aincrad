"""Original non-canonical reserved interior wave62; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02564'
SCENE='E02564'
ROW={'origin': 'E02564', 'entrance_id': '102564', 'model': 'Cite5', 'sx': '0.976111111', 'sy': '1.088218212', 'sz': '0.933620706', 'shell_width': '16.242488882', 'shell_depth': '9.560276032', 'ground_storey_height': '4.066671459', 'upper_storey_height': '3.384358640', 'storeys': '3', 'door_width': '2.206011110', 'door_height': '2.983894338', 'door_local_x': '0.000000000', 'threshold_x': '4018.579527435', 'threshold_z': '1864.267071533', 'outward_x': '-0.274127074', 'outward_z': '0.961693479'}
PROFILE=['Maison des collecteurs de feuilles de jardin de fête', 'Maison des collecteurs de feuilles de jardin de fête', 'occupants partagent herbier et lettres', 'maison_des_collecteurs_de_feuilles_de_jardin_de_fête', 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'counter:herbariumopen:quillstand']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

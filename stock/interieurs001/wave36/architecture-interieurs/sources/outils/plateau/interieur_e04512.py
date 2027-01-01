"""Original non-canonical reserved interior wave36; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04512'
SCENE='E04512'
ROW={'origin': 'E04512', 'entrance_id': '104512', 'model': 'Cite10', 'sx': '0.933888861', 'sy': '1.001092196', 'sz': '1.079310404', 'shell_width': '15.539910642', 'shell_depth': '11.052138537', 'ground_storey_height': '4.035402640', 'upper_storey_height': '3.113396728', 'storeys': '2', 'door_width': '2.110588825', 'door_height': '2.744994800', 'door_local_x': '0.000000000', 'threshold_x': '2969.091032257', 'threshold_z': '2231.459027710', 'outward_x': '0.306027644', 'outward_z': '-0.952022626'}
PROFILE=['Maison des lettres de jardiniers', 'Maison des lettres de jardiniers', 'occupants partagent lettres et herbier', 'maison_des_lettres_de_jardiniers', 'lettres', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'steppedbench:quillstand:planter']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

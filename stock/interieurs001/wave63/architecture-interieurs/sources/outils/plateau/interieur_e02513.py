"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02513'
SCENE='E02513'
ROW={'origin': 'E02513', 'entrance_id': '102513', 'model': 'Cite9', 'sx': '0.911666659', 'sy': '1.091159463', 'sz': '1.012068950', 'shell_width': '15.170133213', 'shell_depth': '10.363586048', 'ground_storey_height': '4.077662913', 'upper_storey_height': '3.393505930', 'storeys': '3', 'door_width': '2.060366650', 'door_height': '2.991959247', 'door_local_x': '0.000000000', 'threshold_x': '2654.221764526', 'threshold_z': '1846.154315186', 'outward_x': '-0.661573642', 'outward_z': '-0.749880201'}
PROFILE=["Maison des collecteurs de feuilles de jardin d'automne", "Maison des collecteurs de feuilles de jardin d'automne", 'occupants partagent herbier et lettres', "maison_des_collecteurs_de_feuilles_de_jardin_d'automne", 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:herbariumopen:quillstand']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

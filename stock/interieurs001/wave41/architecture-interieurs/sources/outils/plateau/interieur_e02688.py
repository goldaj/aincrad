"""Original non-canonical reserved interior wave41; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02688'
SCENE='E02688'
ROW={'origin': 'E02688', 'entrance_id': '102688', 'model': 'Cite2', 'sx': '1.076666705', 'sy': '0.987321615', 'sz': '0.864655150', 'shell_width': '17.915733977', 'shell_depth': '8.854068738', 'ground_storey_height': '3.979893431', 'upper_storey_height': '3.070570223', 'storeys': '2', 'door_width': '2.433266754', 'door_height': '2.707235869', 'door_local_x': '0.000000000', 'threshold_x': '4096.868434906', 'threshold_z': '1877.542452698', 'outward_x': '0.221037875', 'outward_z': '-0.975265224'}
PROFILE=['Maison des chercheurs de feuillage', 'Maison des chercheurs de feuillage', 'occupants partagent herbier et lettres', 'maison_des_chercheurs_de_feuillage', 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:herbariumopen:writingcase']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

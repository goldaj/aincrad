"""Original non-canonical reserved interior wave61; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02439'
SCENE='E02439'
ROW={'origin': 'E02439', 'entrance_id': '102439', 'model': 'Cite0', 'sx': '1.146111086', 'sy': '1.076868296', 'sz': '1.175000016', 'shell_width': '19.071288465', 'shell_depth': '12.032000165', 'ground_storey_height': '4.123328704', 'upper_storey_height': '3.349060400', 'storeys': '2', 'door_width': '2.590211053', 'door_height': '2.952772867', 'door_local_x': '0.000000000', 'threshold_x': '2906.486584320', 'threshold_z': '1828.725069580', 'outward_x': '-0.083677844', 'outward_z': '-0.996492859'}
PROFILE=['Maison des collecteurs de feuilles de jardin de halte', 'Maison des collecteurs de feuilles de jardin de halte', 'occupants partagent herbier et lettres', 'maison_des_collecteurs_de_feuilles_de_jardin_de_halte', 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:herbariumopen:quillstand']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

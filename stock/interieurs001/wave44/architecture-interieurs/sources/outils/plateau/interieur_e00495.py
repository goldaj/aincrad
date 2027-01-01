"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00495'
SCENE='E00495'
ROW={'origin': 'E00495', 'entrance_id': '100495', 'model': 'Cite9', 'sx': '0.926111110', 'sy': '1.001773119', 'sz': '0.921551747', 'shell_width': '15.410488873', 'shell_depth': '9.436689884', 'ground_storey_height': '3.743626146', 'upper_storey_height': '3.115514400', 'storeys': '3', 'door_width': '2.093011109', 'door_height': '2.746861892', 'door_local_x': '0.000000000', 'threshold_x': '2457.682804260', 'threshold_z': '1395.776087036', 'outward_x': '-0.514439548', 'outward_z': '0.857526648'}
PROFILE=['Maison des peseurs des plantes médicinales', 'Maison des peseurs des plantes médicinales', 'occupants partagent herbier et lettres', 'maison_des_peseurs_des_plantes_médicinales', 'herbier', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:scale:herbariumopen']
INDEX=1
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

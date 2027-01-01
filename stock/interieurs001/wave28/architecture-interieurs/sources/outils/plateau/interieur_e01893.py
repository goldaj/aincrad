"""Original non-canonical reserved interior wave28; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01893'
SCENE='E01893'
ROW={'origin': 'E01893', 'entrance_id': '101893', 'model': 'Cite5', 'sx': '1.102222255', 'sy': '1.086938143', 'sz': '1.149137985', 'shell_width': '18.340978315', 'shell_depth': '11.767172967', 'ground_storey_height': '4.061887840', 'upper_storey_height': '3.380377624', 'storeys': '3', 'door_width': '2.491022295', 'door_height': '2.980384387', 'door_local_x': '0.000000000', 'threshold_x': '4339.934957275', 'threshold_z': '1724.119167480', 'outward_x': '0.367962267', 'outward_z': '-0.929840723'}
PROFILE=['Cercle des lectures sur les feuilles', 'Cercle des lectures sur les feuilles', 'occupants partagent volumes et herbier', 'cercle_des_lectures_sur_les_feuilles', 'volumes', 'effets', 'herbier', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'lowcase:bookrest:herbariumopen']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

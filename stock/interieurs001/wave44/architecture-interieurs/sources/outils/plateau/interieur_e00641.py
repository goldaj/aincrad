"""Original non-canonical reserved interior wave44; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e00641'
SCENE='E00641'
ROW={'origin': 'E00641', 'entrance_id': '100641', 'model': 'Cite4', 'sx': '1.439444462', 'sy': '1.004693389', 'sz': '1.140517211', 'shell_width': '23.952355849', 'shell_depth': '11.678896237', 'ground_storey_height': '3.846970986', 'upper_storey_height': '3.124596440', 'storeys': '2', 'door_width': '3.253144484', 'door_height': '2.754869272', 'door_local_x': '0.000000000', 'threshold_x': '3333.562310486', 'threshold_z': '1441.635139160', 'outward_x': '-0.122908671', 'outward_z': '0.992417986'}
PROFILE=['Salon des herbiers et pigments', 'Salon des herbiers et pigments', 'occupants partagent herbier et graphique', 'salon_des_herbiers_et_pigments', 'herbier', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:herbariumopen:pigmenttray']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

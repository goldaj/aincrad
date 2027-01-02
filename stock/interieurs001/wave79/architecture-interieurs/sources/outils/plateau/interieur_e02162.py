"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02162'
SCENE='E02162'
ROW={'origin': 'E02162', 'entrance_id': '102162', 'model': 'Cite3', 'sx': '1.168333310', 'sy': '1.097692847', 'sz': '0.979310347', 'shell_width': '19.441066273', 'shell_depth': '10.028137956', 'ground_storey_height': '3.941815014', 'upper_storey_height': '3.413824755', 'storeys': '3', 'door_width': '2.640433280', 'door_height': '3.009873787', 'door_local_x': '0.000000000', 'threshold_x': '1163.338611908', 'threshold_z': '1789.198574829', 'outward_x': '0.476391655', 'outward_z': '0.879233184'}
PROFILE=['Salle des maquettes de ponts et herbiers', 'Salle des maquettes de ponts et herbiers', 'occupants partagent carte et herbier', 'salle_des_maquettes_de_ponts_et_herbiers', 'carte', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:bridge:herbariumopen']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

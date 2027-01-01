"""Original non-canonical reserved interior wave71; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01541'
SCENE='E01541'
ROW={'origin': 'E01541', 'entrance_id': '101541', 'model': 'Cite4', 'sx': '1.020000056', 'sy': '1.082796454', 'sz': '1.109482716', 'shell_width': '16.972800934', 'shell_depth': '11.361103011', 'ground_storey_height': '4.146027624', 'upper_storey_height': '3.367496973', 'storeys': '2', 'door_width': '2.305200127', 'door_height': '2.969027878', 'door_local_x': '0.000000000', 'threshold_x': '2403.320799942', 'threshold_z': '1667.336600952', 'outward_x': '0.137444534', 'outward_z': '0.990509465'}
PROFILE=['Salle des maquettes de ponts en caisse', 'Salle des maquettes de ponts en caisse', 'occupants partagent formes et carte', 'salle_des_maquettes_de_ponts_en_caisse', 'formes', 'effets', 'carte', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'counter:bridge:seedbox']
INDEX=9
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

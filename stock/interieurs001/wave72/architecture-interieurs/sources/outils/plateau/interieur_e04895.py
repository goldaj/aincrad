"""Original non-canonical reserved interior wave72; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04895'
SCENE='E04895'
ROW={'origin': 'E04895', 'entrance_id': '104895', 'model': 'Cite5', 'sx': '0.736666673', 'sy': '1.024216890', 'sz': '1.173275862', 'shell_width': '12.258133433', 'shell_depth': '12.014344823', 'ground_storey_height': '3.827498519', 'upper_storey_height': '3.185314529', 'storeys': '3', 'door_width': '1.664866680', 'door_height': '2.808402713', 'door_local_x': '0.000000000', 'threshold_x': '2232.427080994', 'threshold_z': '2304.546352539', 'outward_x': '-0.629727207', 'outward_z': '0.776816352'}
PROFILE=['Salle des passerelles et sonneries de marché', 'Salle des passerelles et sonneries de marché', 'occupants partagent carte et effets', 'salle_des_passerelles_et_sonneries_de_marché', 'carte', 'effets', 'effets', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:bridge:bell']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

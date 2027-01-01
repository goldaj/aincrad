"""Original non-canonical reserved interior wave37; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01035'
SCENE='E01035'
ROW={'origin': 'E01035', 'entrance_id': '101035', 'model': 'Cite3', 'sx': '0.947222213', 'sy': '1.156807542', 'sz': '1.259482767', 'shell_width': '15.761777632', 'shell_depth': '12.897103537', 'ground_storey_height': '4.154095883', 'upper_storey_height': '3.597671455', 'storeys': '3', 'door_width': '2.140722202', 'door_height': '3.171966280', 'door_local_x': '0.000000000', 'threshold_x': '2724.673096924', 'threshold_z': '1547.862012939', 'outward_x': '0.506033769', 'outward_z': '0.862513666'}
PROFILE=['Salle des peignes de cérémonie', 'Salle des peignes de cérémonie', 'occupants partagent formes et textile', 'salle_des_peignes_de_cérémonie', 'formes', 'effets', 'textile', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'shelf:comb:braidframe']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

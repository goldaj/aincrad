"""Original non-canonical reserved interior wave70; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01403'
SCENE='E01403'
ROW={'origin': 'E01403', 'entrance_id': '101403', 'model': 'Cite4', 'sx': '1.113888907', 'sy': '1.018365026', 'sz': '1.068103483', 'shell_width': '18.535111406', 'shell_depth': '10.937379669', 'ground_storey_height': '3.899319683', 'upper_storey_height': '3.167115229', 'storeys': '2', 'door_width': '2.517388929', 'door_height': '2.792356900', 'door_local_x': '0.000000000', 'threshold_x': '2502.148488445', 'threshold_z': '1626.678571777', 'outward_x': '-0.051464467', 'outward_z': '-0.998674826'}
PROFILE=['Salle des rations pour copistes de nuit', 'Salle des rations pour copistes de nuit', 'occupants partagent effets et lettres', 'salle_des_rations_pour_copistes_de_nuit', 'effets', 'effets', 'lettres', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'chestdesk:breadboard:quillstand']
INDEX=4
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

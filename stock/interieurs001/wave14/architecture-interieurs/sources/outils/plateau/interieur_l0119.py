"""Original non-canonical reserved interior wave14; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v8 import construire as build,lancer
CLE='l0119'
SCENE='L0119'
ROW={'origin': 'L0119', 'entrance_id': '300119', 'model': 'Logette1', 'sx': '1.394319913', 'sy': '1.096699953', 'sz': '1.237554710', 'shell_width': '13.006216146', 'shell_depth': '7.801544890', 'ground_storey_height': '4.440538110', 'upper_storey_height': '3.631173545', 'storeys': '2', 'door_width': '2.573914559', 'door_height': '3.155205765', 'door_local_x': '-4.192719977', 'threshold_x': '2263.528212675', 'threshold_z': '3743.384214240', 'outward_x': '-0.707107123', 'outward_z': '-0.707106439'}
PROFILE=['Logette des lettres aux proches', 'Logette des lettres aux proches', 'couple écrit aux amis de voyage', 'letters_to_friends', 'lettres', 'effets', 'volumes', '375244', '5aa18a', 'a16d7d', 'b6e3d2', '736351', 'vie']
INDEX=9
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

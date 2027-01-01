"""Original non-canonical reserved interior wave50; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02521'
SCENE='E02521'
ROW={'origin': 'E02521', 'entrance_id': '102521', 'model': 'Cite3', 'sx': '1.091111113', 'sy': '1.059999228', 'sz': '0.913793069', 'shell_width': '18.156088913', 'shell_depth': '9.357241032', 'ground_storey_height': '3.806457226', 'upper_storey_height': '3.296597598', 'storeys': '3', 'door_width': '2.465911114', 'door_height': '2.906517882', 'door_local_x': '0.000000000', 'threshold_x': '1270.851373596', 'threshold_z': '1847.651086426', 'outward_x': '0.675718865', 'outward_z': '-0.737159424'}
PROFILE=['Maison des herbiers à la lampe', 'Maison des herbiers à la lampe', 'occupants partagent herbier et formes', 'maison_des_herbiers_à_la_lampe', 'herbier', 'effets', 'formes', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'steppedbench:herbariumopen:candlestand']
INDEX=16
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

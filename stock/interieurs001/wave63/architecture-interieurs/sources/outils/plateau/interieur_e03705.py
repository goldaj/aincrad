"""Original non-canonical reserved interior wave63; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e03705'
SCENE='E03705'
ROW={'origin': 'E03705', 'entrance_id': '103705', 'model': 'Cite11', 'sx': '1.382777831', 'sy': '1.140993953', 'sz': '0.983620670', 'shell_width': '23.009423109', 'shell_depth': '10.072275660', 'ground_storey_height': '4.097309284', 'upper_storey_height': '3.548491193', 'storeys': '3', 'door_width': '3.125077898', 'door_height': '3.128605418', 'door_local_x': '0.000000000', 'threshold_x': '4308.060487823', 'threshold_z': '2097.011375732', 'outward_x': '-0.331502551', 'outward_z': '0.943454323'}
PROFILE=['Atelier des navettes à motif de tiges', 'Atelier des navettes à motif de tiges', 'occupants partagent formes et herbier', 'atelier_des_navettes_à_motif_de_tiges', 'formes', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'pairedplinth:shuttle:herbariumopen']
INDEX=19
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

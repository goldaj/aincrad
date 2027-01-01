"""Original non-canonical reserved interior wave34; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04187'
SCENE='E04187'
ROW={'origin': 'E04187', 'entrance_id': '104187', 'model': 'Cite11', 'sx': '1.288888918', 'sy': '1.109234571', 'sz': '1.189655223', 'shell_width': '21.447111591', 'shell_depth': '12.182069487', 'ground_storey_height': '3.983261346', 'upper_storey_height': '3.449719517', 'storeys': '3', 'door_width': '2.912888954', 'door_height': '3.041521195', 'door_local_x': '0.000000000', 'threshold_x': '4839.652351379', 'threshold_z': '2176.737079468', 'outward_x': '-0.474088202', 'outward_z': '-0.880477357'}
PROFILE=['Maison des petits dessins de jardin', 'Maison des petits dessins de jardin', 'occupants partagent graphique et herbier', 'maison_des_petits_dessins_de_jardin', 'graphique', 'effets', 'herbier', '60564a', 'a69c88', '7b8264', 'e7dfc9', '484238', 'desk:slate:herbariumopen']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

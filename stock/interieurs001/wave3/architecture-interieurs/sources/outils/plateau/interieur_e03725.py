"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e03725'
SCENE='E03725'
ROW={'origin': 'E03725', 'entrance_id': '103725', 'model': 'Cite4', 'sx': '0.989444444', 'sy': '1.044477582', 'sz': '1.028448255', 'shell_width': '16.464355549', 'shell_depth': '10.531310134', 'ground_storey_height': '3.999304661', 'upper_storey_height': '3.248325280', 'storeys': '2', 'door_width': '2.236144443', 'door_height': '2.863957530', 'door_local_x': '0.000000000', 'threshold_x': '1320.639815216', 'threshold_z': '2091.886268311', 'outward_x': '0.349389848', 'outward_z': '-0.936977446'}
PROFILE=['Foyer des amateurs de sceaux figuratifs', 'Sceaux figuratifs', 'collectionneurs de cachets non fonctionnels', 'sceaux_piedestaux', 'cachets', 'rangement', 'boites', '604c42', 'b09572', '806657', 'e9d8b6', '546d6b', 'cabinet']
INDEX=20
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

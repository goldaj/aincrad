"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e01471'
SCENE='E01471'
ROW={'origin': 'E01471', 'entrance_id': '101471', 'model': 'Cite1', 'sx': '0.765000035', 'sy': '0.952631891', 'sz': '1.125000027', 'shell_width': '12.729600586', 'shell_depth': '11.520000275', 'ground_storey_height': '3.559985376', 'upper_storey_height': '2.962685180', 'storeys': '3', 'door_width': '1.728900080', 'door_height': '2.612116645', 'door_local_x': '0.000000000', 'threshold_x': '1407.746891174', 'threshold_z': '1643.522458801', 'outward_x': '0.693904698', 'outward_z': '-0.720066851'}
PROFILE=['Maison des amateurs de plumes', 'Amateurs de plumes', 'amateurs de plumes, encres et motifs figuratifs', 'plumes_cabinet', 'plumes', 'rangement', 'lettres', '4a7349', '66b272', '5f618e', 'afdebc', '755e57', 'cabinet']
INDEX=8
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e03612'
SCENE='E03612'
ROW={'origin': 'E03612', 'entrance_id': '103612', 'model': 'Rue3', 'sx': '0.651111137', 'sy': '1.045738101', 'sz': '1.141379367', 'shell_width': '10.834489317', 'shell_depth': '11.687724721', 'ground_storey_height': '4.031320379', 'upper_storey_height': '3.252245494', 'storeys': '3', 'door_width': '1.209764492', 'door_height': '2.791074992', 'door_local_x': '0.000000000', 'threshold_x': '4317.250828400', 'threshold_z': '2065.524107056', 'outward_x': '0.304698062', 'outward_z': '-0.952448996'}
PROFILE=['La poterie des coquilles', 'Poterie des coquilles', 'potier à motifs de coquillages', 'niches', 'coquilles', 'etatere', 'pots', '655c52', 'b9aa89', '577c7e', 'e7d9be', '855f56', 'galerie']
INDEX=28
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

"""Original non-canonical reserved interior wave27; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01346'
SCENE='E01346'
ROW={'origin': 'E01346', 'entrance_id': '101346', 'model': 'Cite10', 'sx': '0.731111106', 'sy': '1.014742017', 'sz': '1.055172397', 'shell_width': '12.165688797', 'shell_depth': '10.804965346', 'ground_storey_height': '4.090425070', 'upper_storey_height': '3.155847672', 'storeys': '2', 'door_width': '1.652311099', 'door_height': '2.782422610', 'door_local_x': '0.000000000', 'threshold_x': '4167.350090637', 'threshold_z': '1623.309128723', 'outward_x': '-0.486792813', 'outward_z': '0.873517462'}
PROFILE=['Maison des peignes et motifs de coiffure', 'Maison des peignes et motifs de coiffure', 'occupants partagent formes et graphique', 'peignes_et_motifs_de_coiffure', 'formes', 'effets', 'graphique', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'chestdesk:comb:tilemodel']
INDEX=5
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

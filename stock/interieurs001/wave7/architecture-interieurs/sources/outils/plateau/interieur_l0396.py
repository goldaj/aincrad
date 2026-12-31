"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0396'
SCENE='L0396'
ROW={'origin': 'L0396', 'entrance_id': '300396', 'model': 'Logette1', 'sx': '1.224428251', 'sy': '0.936200023', 'sz': '1.240166303', 'shell_width': '11.421466724', 'shell_depth': '7.818008372', 'ground_storey_height': '3.790673892', 'upper_storey_height': '3.099758275', 'storeys': '2', 'door_width': '2.260294551', 'door_height': '2.693447465', 'door_local_x': '-3.681855750', 'threshold_x': '2303.459393120', 'threshold_z': '3224.711988477', 'outward_x': '-0.382683050', 'outward_z': '-0.923879691'}
PROFILE=['Atelier des cahiers à petits motifs', 'Cahiers à motifs', 'artisan de carnets figuratifs', 'cahiers_motifs', 'manuscrit', 'boites', 'graphique', '6c4246', 'bf7a71', '5d855b', 'e3b9b6', '565675', 'atelier']
INDEX=22
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

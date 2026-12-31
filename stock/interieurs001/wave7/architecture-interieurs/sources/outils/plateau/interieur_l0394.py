"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0394'
SCENE='L0394'
ROW={'origin': 'L0394', 'entrance_id': '300394', 'model': 'Logette0', 'sx': '1.224428323', 'sy': '0.973999977', 'sz': '1.240166264', 'shell_width': '11.421467395', 'shell_depth': '7.818008131', 'ground_storey_height': '3.943725907', 'upper_storey_height': '3.224913924', 'storeys': '3', 'door_width': '2.260294684', 'door_height': '2.802197934', 'door_local_x': '0.000000000', 'threshold_x': '2325.741269677', 'threshold_z': '3237.941772251', 'outward_x': '0.382682711', 'outward_z': '0.923879831'}
PROFILE=['Logette des bouquets en argile', 'Bouquets en argile', 'potier de décors de plantes et récipients', 'bouquets_argile', 'herbier', 'étagères', 'pots', '633d4a', 'b86c77', '5e7954', 'e3b6bd', '565d75', 'atelier']
INDEX=21
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

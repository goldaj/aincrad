"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e02258'
SCENE='E02258'
ROW={'origin': 'E02258', 'entrance_id': '102258', 'model': 'Rue4', 'sx': '0.912222246', 'sy': '1.004966617', 'sz': '1.254310391', 'shell_width': '15.179378175', 'shell_depth': '12.844138405', 'ground_storey_height': '3.974642969', 'upper_storey_height': '3.125446178', 'storeys': '2', 'door_width': '1.694908933', 'door_height': '2.682255900', 'door_local_x': '0.000000000', 'threshold_x': '3498.246196213', 'threshold_z': '1796.694256592', 'outward_x': '-0.181205757', 'outward_z': '-0.983445206'}
PROFILE=['Librairie des cahiers de jardin', 'Cahiers de jardin', 'libraire de cahiers figuratifs et herbier', 'livres_jardin_console', 'volumes', 'étagères', 'herbier', '70543c', 'baa17c', '6d7f63', 'eadabd', '84644f', 'cabinet']
INDEX=10
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

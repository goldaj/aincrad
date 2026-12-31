"""Original non-canonical interior, exact reserved inventory row wave8. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v2 import construire as build,lancer
CLE='l0237'
SCENE='L0237'
ROW={'origin': 'L0237', 'entrance_id': '300237', 'model': 'Logette5', 'sx': '1.247785196', 'sy': '1.045500040', 'sz': '1.328691564', 'shell_width': '11.639340307', 'shell_depth': '8.376071619', 'ground_storey_height': '4.233229662', 'upper_storey_height': '3.461650633', 'storeys': '2', 'door_width': '2.303411472', 'door_height': '3.007903615', 'door_local_x': '3.752090084', 'threshold_x': '2247.703674322', 'threshold_z': '4569.393142913', 'outward_x': '0.999017512', 'outward_z': '-0.044317153'}
PROFILE=['Logette des vases à motifs géométriques', 'Vases géométriques', 'potier de vases à décors abstraits', 'vases_geo', 'pots', 'étagères', 'formes', '426a48', '75c789', '635a85', 'b6e3c6', '756157', 'atelier']
INDEX=7
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

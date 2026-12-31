"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e02670'
SCENE='E02670'
ROW={'origin': 'E02670', 'entrance_id': '102670', 'model': 'Rue7', 'sx': '0.886666659', 'sy': '1.009217143', 'sz': '1.184482722', 'shell_width': '14.754133210', 'shell_depth': '12.129103077', 'ground_storey_height': '4.151919327', 'upper_storey_height': '3.138665315', 'storeys': '2', 'door_width': '1.647426653', 'door_height': '2.693600555', 'door_local_x': '0.000000000', 'threshold_x': '2054.869067688', 'threshold_z': '1873.247305908', 'outward_x': '0.262020749', 'outward_z': '-0.965062240'}
PROFILE=['Épicerie des mélanges doux', 'Mélanges doux', "marchand d'épices en flacons gradués", 'epices_carrousel', 'fioles', 'comptoir', 'pots', '69503b', 'ad9669', '905d5c', 'e5d6ba', '5b7655', 'axes']
INDEX=11
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

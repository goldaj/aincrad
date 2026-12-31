"""Original non-canonical interior, exact reserved inventory row wave4. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v4 import construire as build,lancer
CLE='e04411'
SCENE='E04411'
ROW={'origin': 'E04411', 'entrance_id': '104411', 'model': 'Rue7', 'sx': '0.803888885', 'sy': '1.002373338', 'sz': '1.062068956', 'shell_width': '13.376711053', 'shell_depth': '10.875586112', 'ground_storey_height': '4.123763911', 'upper_storey_height': '3.117381080', 'storeys': '2', 'door_width': '1.493625549', 'door_height': '2.675334438', 'door_local_x': '0.000000000', 'threshold_x': '2285.212403870', 'threshold_z': '2216.455297852', 'outward_x': '0.588914266', 'outward_z': '-0.808195513'}
PROFILE=['Épicerie des graines et bocaux', 'Graines et bocaux', "marchand d'épices et petites graines", 'epices_tiroirs', 'fioles', 'réserve', 'pots', '70543a', 'ab986a', '7f8a64', 'eadbbe', '8d5b50', 'cabinet']
INDEX=24
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

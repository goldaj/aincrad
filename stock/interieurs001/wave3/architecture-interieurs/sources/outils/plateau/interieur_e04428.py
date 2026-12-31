"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v3 import construire as build,lancer
CLE='e04428'
SCENE='E04428'
ROW={'origin': 'E04428', 'entrance_id': '104428', 'model': 'Rue3', 'sx': '1.367222186', 'sy': '1.037046790', 'sz': '0.963793110', 'shell_width': '22.750577181', 'shell_depth': '9.869241442', 'ground_storey_height': '3.997815376', 'upper_storey_height': '3.225215517', 'storeys': '3', 'door_width': '2.540298822', 'door_height': '2.767877883', 'door_local_x': '0.000000000', 'threshold_x': '4106.557001572', 'threshold_z': '2218.308292542', 'outward_x': '0.254770736', 'outward_z': '-0.967001485'}
PROFILE=['Poterie des carafes de jardin', 'Carafes de jardin', 'potier de petits arrosoirs et récipients décoratifs', 'carafes_terrasse', 'pots', 'desserte', 'herbier', '625647', 'b6a17b', '64846e', 'e5d9c0', '8d6654', 'atelier']
INDEX=26
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

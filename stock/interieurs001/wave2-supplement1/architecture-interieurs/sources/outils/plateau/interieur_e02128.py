"""Original non-canonical interior, exact reserved inventory row wave2. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_layout_top_v2 import construire as build,lancer
CLE='e02128'
SCENE='E02128'
ROW={'origin': 'E02128', 'entrance_id': '102128', 'model': 'Rue3', 'sx': '0.728888884', 'sy': '1.052345276', 'sz': '0.828448298', 'shell_width': '12.128711035', 'shell_depth': '8.483310566', 'ground_storey_height': '4.056791039', 'upper_storey_height': '3.272793808', 'storeys': '3', 'door_width': '1.354275547', 'door_height': '2.808709541', 'door_local_x': '0.000000000', 'threshold_x': '2802.236651306', 'threshold_z': '1781.699577026', 'outward_x': '0.598044870', 'outward_z': '0.801462621'}
PROFILE=['Atelier des bols et tasses peints', 'Bols et tasses', 'potier de bols décorés', 'bols_etagere', 'tasses', 'réserve', 'pots', '715646', 'aa9774', '567c85', 'e7d8bd', '986e4e', 'galerie']
INDEX=8
VARIANT="wave2"
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,VARIANT,2)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

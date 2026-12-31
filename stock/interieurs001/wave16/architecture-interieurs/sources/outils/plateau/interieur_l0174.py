"""Original non-canonical reserved interior wave16; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v10 import construire as build,lancer
CLE='l0174'
SCENE='L0174'
ROW={'origin': 'L0174', 'entrance_id': '300174', 'model': 'Logette0', 'sx': '1.295956475', 'sy': '1.048599958', 'sz': '1.308520258', 'shell_width': '12.088682001', 'shell_depth': '8.248911708', 'ground_storey_height': '4.245781232', 'upper_storey_height': '3.471914462', 'storeys': '3', 'door_width': '2.392335653', 'door_height': '3.016822080', 'door_local_x': '0.000000000', 'threshold_x': '2270.702521187', 'threshold_z': '3544.927112719', 'outward_x': '-0.155055561', 'outward_z': '0.987905751'}
PROFILE=['Logette des petits ornements de cuivre', 'Logette des petits ornements de cuivre', 'artisan de clochettes décoratives', 'copper_decor2', 'formes', 'effets', 'souvenirs', '574b41', '988776', '627e78', 'e3dac6', '463b33', 'pairedplinth:bell:candlestand']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

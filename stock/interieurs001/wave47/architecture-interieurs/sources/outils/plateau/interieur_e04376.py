"""Original non-canonical reserved interior wave47; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04376'
SCENE='E04376'
ROW={'origin': 'E04376', 'entrance_id': '104376', 'model': 'Cite9', 'sx': '1.251111115', 'sy': '1.016705632', 'sz': '0.823275870', 'shell_width': '20.818488955', 'shell_depth': '8.430344911', 'ground_storey_height': '3.799428948', 'upper_storey_height': '3.161954516', 'storeys': '3', 'door_width': '2.827511120', 'door_height': '2.787806844', 'door_local_x': '0.000000000', 'threshold_x': '3862.966838074', 'threshold_z': '2209.839256897', 'outward_x': '0.241244453', 'outward_z': '-0.970464381'}
PROFILE=['Maison des apprentis aux registres', 'Maison des apprentis aux registres', 'occupants partagent lettres et graphique', 'maison_des_apprentis_aux_registres', 'lettres', 'effets', 'graphique', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:slate:ledgeropen']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave26; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01455'
SCENE='E01455'
ROW={'origin': 'E01455', 'entrance_id': '101455', 'model': 'Cite0', 'sx': '1.414444481', 'sy': '1.028074026', 'sz': '0.863793080', 'shell_width': '23.536356159', 'shell_depth': '8.845241137', 'ground_storey_height': '3.936495446', 'upper_storey_height': '3.197310221', 'storeys': '2', 'door_width': '3.196644526', 'door_height': '2.818978980', 'door_local_x': '0.000000000', 'threshold_x': '2308.082318974', 'threshold_z': '1648.996990662', 'outward_x': '0.050244316', 'outward_z': '0.998736957'}
PROFILE=['Salle des lectures de recettes anciennes', 'Salle des lectures de recettes anciennes', 'occupants partagent volumes et tasses', 'lectures_de_recettes_anciennes', 'volumes', 'effets', 'tasses', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'framed:ledgeropen:breadboard']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

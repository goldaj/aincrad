"""Original non-canonical reserved interior wave52; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04200'
SCENE='E04200'
ROW={'origin': 'E04200', 'entrance_id': '104200', 'model': 'Cite6', 'sx': '0.926111096', 'sy': '1.012103438', 'sz': '0.831034493', 'shell_width': '15.410488629', 'shell_depth': '8.509793213', 'ground_storey_height': '4.079788960', 'upper_storey_height': '3.147641693', 'storeys': '2', 'door_width': '2.093011076', 'door_height': '2.775187628', 'door_local_x': '0.000000000', 'threshold_x': '3479.240712280', 'threshold_z': '2187.517279358', 'outward_x': '-0.632029307', 'outward_z': '0.774944485'}
PROFILE=['Atelier des dents de peignes', 'Atelier des dents de peignes', 'occupants partagent formes et lettres', 'atelier_des_dents_de_peignes', 'formes', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:comb:ledgeropen']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

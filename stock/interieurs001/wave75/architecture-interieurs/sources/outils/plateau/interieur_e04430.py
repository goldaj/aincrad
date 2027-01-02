"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04430'
SCENE='E04430'
ROW={'origin': 'E04430', 'entrance_id': '104430', 'model': 'Cite9', 'sx': '1.416666690', 'sy': '0.974463344', 'sz': '1.108620714', 'shell_width': '23.573333728', 'shell_depth': '11.352276115', 'ground_storey_height': '3.641569515', 'upper_storey_height': '3.030580999', 'storeys': '3', 'door_width': '3.201666720', 'door_height': '2.671978488', 'door_local_x': '0.000000000', 'threshold_x': '2922.432436218', 'threshold_z': '2217.750858154', 'outward_x': '0.261178468', 'outward_z': '-0.965290530'}
PROFILE=['Cabinet des pots de jardin à étiquette écrite', 'Cabinet des pots de jardin à étiquette écrite', 'occupants partagent herbier et lettres', 'cabinet_des_pots_de_jardin_à_étiquette_écrite', 'herbier', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'counter:planter:quillstand']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

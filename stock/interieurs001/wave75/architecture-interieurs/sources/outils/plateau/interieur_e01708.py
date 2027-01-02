"""Original non-canonical reserved interior wave75; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e01708'
SCENE='E01708'
ROW={'origin': 'E01708', 'entrance_id': '101708', 'model': 'Cite3', 'sx': '0.997777783', 'sy': '1.113514781', 'sz': '1.077586192', 'shell_width': '16.603022305', 'shell_depth': '11.034482607', 'ground_storey_height': '3.998631579', 'upper_storey_height': '3.463030969', 'storeys': '3', 'door_width': '2.254977789', 'door_height': '3.053257529', 'door_local_x': '0.000000000', 'threshold_x': '2109.668470459', 'threshold_z': '1689.379370728', 'outward_x': '0.505431462', 'outward_z': '-0.862866755'}
PROFILE=['Bureau des étalons de pesée sur carnets', 'Bureau des étalons de pesée sur carnets', 'occupants partagent formes et lettres', 'bureau_des_étalons_de_pesée_sur_carnets', 'formes', 'effets', 'lettres', '61594d', 'aba28a', '72869a', 'e7dec9', '4b453d', 'counter:scale:writingcase']
INDEX=7
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

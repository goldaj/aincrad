"""Original non-canonical reserved interior wave12; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v6 import construire as build,lancer
CLE='l0036'
SCENE='L0036'
ROW={'origin': 'L0036', 'entrance_id': '300036', 'model': 'Logette4', 'sx': '1.355055016', 'sy': '0.955699980', 'sz': '1.327262568', 'shell_width': '12.639953187', 'shell_depth': '8.367063230', 'ground_storey_height': '3.869629220', 'upper_storey_height': '3.164322635', 'storeys': '3', 'door_width': '2.501431559', 'door_height': '2.749548843', 'door_local_x': '0.000000000', 'threshold_x': '2214.125895080', 'threshold_z': '2542.058677336', 'outward_x': '-0.411673534', 'outward_z': '0.911331389'}
PROFILE=['Foyer du préparateur de paniers', 'Foyer du préparateur de paniers', 'voisin qui prépare paniers de marché', 'prep_baskets', 'cordes', 'réserve', 'fruits', '5d543c', 'adad63', '53537e', 'e0e0ad', '6a5475', 'vie']
INDEX=1
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

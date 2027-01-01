"""Original non-canonical reserved interior wave69; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04535'
SCENE='E04535'
ROW={'origin': 'E04535', 'entrance_id': '104535', 'model': 'Cite11', 'sx': '1.196666670', 'sy': '1.124118447', 'sz': '1.131034474', 'shell_width': '19.912533385', 'shell_depth': '11.581793010', 'ground_storey_height': '4.036709344', 'upper_storey_height': '3.496008371', 'storeys': '3', 'door_width': '2.704466674', 'door_height': '3.082332783', 'door_local_x': '0.000000000', 'threshold_x': '2275.905314941', 'threshold_z': '2235.898439026', 'outward_x': '0.631217420', 'outward_z': '-0.775605936'}
PROFILE=['Remise des balais pour foyers de lecture', 'Remise des balais pour foyers de lecture', 'occupants partagent effets et lettres', 'remise_des_balais_pour_foyers_de_lecture', 'effets', 'effets', 'lettres', '69584d', 'ac9a84', 'a17155', 'ddd2bf', '4c403b', 'bench:duster:bookrest']
INDEX=26
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave67; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e04213'
SCENE='E04213'
ROW={'origin': 'E04213', 'entrance_id': '104213', 'model': 'Cite3', 'sx': '0.784999987', 'sy': '1.153437018', 'sz': '1.170689620', 'shell_width': '13.062399789', 'shell_depth': '11.987861709', 'ground_storey_height': '4.141992333', 'upper_storey_height': '3.587189127', 'storeys': '3', 'door_width': '1.774099971', 'door_height': '3.162724304', 'door_local_x': '0.000000000', 'threshold_x': '2151.725010910', 'threshold_z': '2192.315281982', 'outward_x': '-0.206033405', 'outward_z': '0.978544959'}
PROFILE=['Atelier des chandeliers de petites salles de réunion de quartier', 'Atelier des chandeliers de petites salles de réunion de quartier', 'occupants partagent formes et lettres', 'atelier_des_chandeliers_de_petites_salles_de_réunion_de_quartier', 'formes', 'effets', 'lettres', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'bench:candlestand:scale']
INDEX=25
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

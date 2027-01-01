"""Original non-canonical reserved interior wave20; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v14 import construire as build,lancer
CLE='e01788'
SCENE='E01788'
ROW={'origin': 'E01788', 'entrance_id': '101788', 'model': 'Cite1', 'sx': '0.737222210', 'sy': '1.089756370', 'sz': '0.854310349', 'shell_width': '12.267377568', 'shell_depth': '8.748137975', 'ground_storey_height': '4.072419553', 'upper_storey_height': '3.389142309', 'storeys': '3', 'door_width': '1.666122194', 'door_height': '2.988111965', 'door_local_x': '0.000000000', 'threshold_x': '1392.055798950', 'threshold_z': '1711.863912659', 'outward_x': '-0.670815029', 'outward_z': '0.741624701'}
PROFILE=['Atelier des petits cadres tressés', 'Atelier des petits cadres tressés', 'artistes préparent cadres et motifs textiles', 'cadres_tresses', 'textile', 'effets', 'cordes', '6a5546', 'ac9674', '87697e', 'e8e0d2', '554437', 'steppedbench:braidframe:shuttle']
INDEX=11
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

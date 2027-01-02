"""Original non-canonical reserved interior wave79; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02205'
SCENE='E02205'
ROW={'origin': 'E02205', 'entrance_id': '102205', 'model': 'Cite3', 'sx': '0.800555570', 'sy': '0.962346971', 'sz': '0.864655164', 'shell_width': '13.321244683', 'shell_depth': '8.854068879', 'ground_storey_height': '3.455787973', 'upper_storey_height': '2.992899080', 'storeys': '3', 'door_width': '1.809255588', 'door_height': '2.638755395', 'door_local_x': '0.000000000', 'threshold_x': '1322.865729675', 'threshold_z': '1795.227209778', 'outward_x': '-0.667312744', 'outward_z': '0.744777619'}
PROFILE=['Cabinet des cartes de tournois de table', 'Cabinet des cartes de tournois de table', 'occupants partagent lettres et jetons', 'cabinet_des_cartes_de_tournois_de_table', 'lettres', 'effets', 'jetons', '64513f', 'a58c73', '6d8d85', 'e2d5be', '524537', 'framed:writingcase:gameboard']
INDEX=10
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

"""Original non-canonical reserved interior wave23; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v16 import construire as build,lancer
CLE='e02578'
SCENE='E02578'
ROW={'origin': 'E02578', 'entrance_id': '102578', 'model': 'Cite0', 'sx': '0.769444424', 'sy': '1.030877590', 'sz': '0.946551724', 'shell_width': '12.803555209', 'shell_depth': '9.692689657', 'ground_storey_height': '3.947230293', 'upper_storey_height': '3.206029305', 'storeys': '2', 'door_width': '1.738944397', 'door_height': '2.826666352', 'door_local_x': '0.000000000', 'threshold_x': '2241.884469147', 'threshold_z': '1858.009152832', 'outward_x': '0.522944941', 'outward_z': '-0.852366464'}
PROFILE=['Maison des petites collations d accueil', 'Maison des petites collations d accueil', 'habitants partagent boissons et jeux de table', 'petites_collations_accueil', 'pain', 'effets', 'tasses', '735741', 'b18b5f', '627e78', 'e9dfcf', '59422f', 'counter:breadboard:gameboard']
INDEX=14
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

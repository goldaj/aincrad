"""Original non-canonical reserved interior wave18; native QA pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v11 import construire as build,lancer
CLE='e04975'
SCENE='E04975'
ROW={'origin': 'E04975', 'entrance_id': '104975', 'model': 'Cite5', 'sx': '1.315000008', 'sy': '0.983651519', 'sz': '1.072413806', 'shell_width': '21.881600133', 'shell_depth': '10.981517374', 'ground_storey_height': '3.675905726', 'upper_storey_height': '3.059156224', 'storeys': '3', 'door_width': '2.971900018', 'door_height': '2.697172465', 'door_local_x': '0.000000000', 'threshold_x': '1446.988371124', 'threshold_z': '2316.592051392', 'outward_x': '-0.431928342', 'outward_z': '0.901907926'}
PROFILE=['Maison de la circulation des livres', 'Maison de la circulation des livres', 'foyer commun redistribue volumes et signets', 'circulation_livres', 'volumes', 'effets', 'lettres', '735741', 'b18b5f', '6f728a', 'e3dac6', '59422f', 'shelf:bookrest:quillstand']
INDEX=29
NARROW=False
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,NARROW)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX,NARROW)

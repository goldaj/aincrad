"""Original non-canonical interior, exact reserved inventory row wave3. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_layout_top_v2 import construire as build,lancer
CLE='e02651'
SCENE='E02651'
ROW={'origin': 'E02651', 'entrance_id': '102651', 'model': 'Rue3', 'sx': '0.738333340', 'sy': '0.966998994', 'sz': '0.852586205', 'shell_width': '12.285866781', 'shell_depth': '8.730482737', 'ground_storey_height': '3.727781123', 'upper_storey_height': '3.007366872', 'storeys': '3', 'door_width': '1.371823346', 'door_height': '2.580920316', 'door_local_x': '0.000000000', 'threshold_x': '4416.040114136', 'threshold_z': '1880.572306213', 'outward_x': '-0.393941907', 'outward_z': '0.919135340'}
PROFILE=['Atelier des vases des jardins', 'Vases des jardins', 'potier de vases et pots de fleurs', 'vases_niches', 'pots', 'étagères', 'herbier', '62594b', 'b09876', '6e8562', 'eadabc', '88634e', 'cabinet']
INDEX=10
VARIANT="wave3"
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,VARIANT,2)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e00934'
SCENE='E00934'
ROW={'origin': 'E00934', 'entrance_id': '100934', 'model': 'Cite0', 'sx': '0.878888901', 'sy': '1.016068697', 'sz': '1.177586202', 'shell_width': '14.624711320', 'shell_depth': '12.058482708', 'ground_storey_height': '3.890527041', 'upper_storey_height': '3.159973648', 'storeys': '2', 'door_width': '1.986288917', 'door_height': '2.786060367', 'door_local_x': '0.000000000', 'threshold_x': '2695.082041016', 'threshold_z': '1522.339551392', 'outward_x': '0.438214250', 'outward_z': '0.898870553'}
PROFILE=['Maison des messagers de ruelle', 'Messagers', 'relais de messagerie de quartier', 'casiers', 'courrier', 'sacs', 'cachets', '715342', 'b7a074', '596b82', 'd4cbaa', '65453a', 'axes']
INDEX=3
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

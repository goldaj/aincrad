"""Original non-canonical interior, generated from exact reserved inventory row. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch import construire as build,lancer
CLE='e00263'
SCENE='E00263'
ROW={'origin': 'E00263', 'entrance_id': '100263', 'model': 'Cite7', 'sx': '0.724444428', 'sy': '1.013171315', 'sz': '1.061206875', 'shell_width': '12.054755289', 'shell_depth': '10.866758403', 'ground_storey_height': '3.638298193', 'upper_storey_height': '3.150962790', 'storeys': '3', 'door_width': '1.637244408', 'door_height': '2.778115746', 'door_local_x': '0.000000000', 'threshold_x': '3060.188306580', 'threshold_z': '1321.106768494', 'outward_x': '0.584957670', 'outward_z': '0.811063822'}
PROFILE=['Maison des cartes de patrouille', 'Cartes de patrouille', 'groupe de guetteurs de quartier', 'relief', 'carte', 'coffres', 'boussoles', '6d4c3b', 'a88959', '314d59', 'd9cfab', '7e4c40', 'diagonal']
INDEX=0
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

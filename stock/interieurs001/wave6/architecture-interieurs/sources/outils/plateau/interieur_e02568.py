"""Original non-canonical interior, exact reserved inventory row wave6. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_publique_batch_v6 import construire as build,lancer
CLE='e02568'
SCENE='E02568'
ROW={'origin': 'E02568', 'entrance_id': '102568', 'model': 'Cite6', 'sx': '0.806666637', 'sy': '0.994201422', 'sz': '1.232758597', 'shell_width': '13.422932840', 'shell_depth': '12.623448036', 'ground_storey_height': '4.007625931', 'upper_storey_height': '3.091966422', 'storeys': '2', 'door_width': '1.823066600', 'door_height': '2.726100298', 'door_local_x': '0.000000000', 'threshold_x': '1702.747725220', 'threshold_z': '1866.173371582', 'outward_x': '0.503472411', 'outward_z': '0.864011303'}
PROFILE=['Maison des ateliers de petits papiers', 'Petits papiers', 'apprentis des carnets et plans figuratifs', 'papiers_atelier', 'manuscrit', 'tables', 'lettres', '3e6159', '66b2b0', '785782', 'afdade', '747557', 'atelier']
INDEX=12
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX,EXTENSION)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

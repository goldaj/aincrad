"""Original non-canonical interior, exact reserved inventory row wave7. QA native pending."""
import sys,os
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
sys.path.insert(0,str(HERE/'batch_shared'/'architecture-interieurs'))
if os.getenv('AINCRAD_RECETTES'):sys.path.append(os.environ['AINCRAD_RECETTES'])
from architecture_logette_batch_v1 import construire as build,lancer
CLE='l0123'
SCENE='L0123'
ROW={'origin': 'L0123', 'entrance_id': '300123', 'model': 'Logette3', 'sx': '1.353916248', 'sy': '1.058099985', 'sz': '1.272690335', 'shell_width': '12.629330757', 'shell_depth': '8.023039873', 'ground_storey_height': '4.284246840', 'upper_storey_height': '3.503369051', 'storeys': '3', 'door_width': '2.499329393', 'door_height': '3.044153657', 'door_local_x': '0.000000000', 'threshold_x': '2189.562493262', 'threshold_z': '4424.665781139', 'outward_x': '-0.005235630', 'outward_z': '-0.999986294'}
PROFILE=['Atelier des petites cuillères en bois', 'Cuillères de bois', 'artisan d’ustensiles décoratifs non dangereux', 'cuilleres', 'formes', 'rangement', 'gabarits', '757348', 'b3bf71', '5b8485', 'dde3b6', '755674', 'atelier']
INDEX=2
EXTENSION=False
def construire(cle=CLE):
    if cle!=CLE:raise ValueError('Address mismatch')
    return build(ROW,PROFILE,INDEX)
if __name__=='__main__':lancer(CLE,SCENE,ROW,PROFILE,INDEX)

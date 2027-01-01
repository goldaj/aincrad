"""E08674 — Maison-atelier de pains ronds à deux croissants ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E08674', 'entrance_id': '108674', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+11', 'plan_x': '1709.450000000', 'plan_z': '3158.730000000', 'game_x': '4543.450195312', 'game_y': '0.170000002', 'game_z': '2940.729980469', 'angle_rad': '0.472111581', 'sx': '1.343333339', 'sy': '1.084095955', 'sz': '1.103448268', 'threshold_x': '4540.880913696', 'threshold_z': '2945.761619873', 'outward_x': '-0.454767893', 'outward_z': '0.890609995', 'shell_width': '22.353066767', 'shell_depth': '11.299310265', 'ground_storey_height': '4.051266583', 'upper_storey_height': '3.371538420', 'storeys': '3', 'door_width': '3.035933347', 'door_height': '2.972591108', 'door_local_x': '0.000000000', 'door_local_z': '5.649655133', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=239
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

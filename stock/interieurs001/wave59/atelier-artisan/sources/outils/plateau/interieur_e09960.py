"""E09960 — Maison-atelier de maquettes de pontons à deux piliers et rampe ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E09960', 'entrance_id': '109960', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+12', 'plan_x': '-1615.840000000', 'plan_z': '3348.520000000', 'game_x': '1218.160034180', 'game_y': '-0.059999999', 'game_z': '3130.520019531', 'angle_rad': '-0.233699601', 'sx': '1.222777735', 'sy': '1.119214058', 'sz': '1.239655215', 'threshold_x': '1219.629868469', 'threshold_z': '3136.694518433', 'outward_x': '0.231578132', 'outward_z': '0.972816308', 'shell_width': '20.347021508', 'shell_depth': '12.694069406', 'ground_storey_height': '4.182502934', 'upper_storey_height': '3.480755720', 'storeys': '3', 'door_width': '2.763477681', 'door_height': '3.068884947', 'door_local_x': '0.000000000', 'door_local_z': '6.347034703', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=385
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

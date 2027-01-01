"""E09195 — Maison-atelier de présentation des petits bols de baies en quartiers ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E09195', 'entrance_id': '109195', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+11', 'plan_x': '-1639.830000000', 'plan_z': '3235.500000000', 'game_x': '1194.170043945', 'game_y': '0.079999998', 'game_z': '3017.500000000', 'angle_rad': '-2.969154121', 'sx': '0.818333341', 'sy': '1.030250430', 'sz': '1.100862056', 'threshold_x': '1195.137169266', 'threshold_z': '3011.947178345', 'outward_x': '0.171585225', 'outward_z': '-0.985169280', 'shell_width': '13.617066792', 'shell_depth': '11.272827457', 'ground_storey_height': '3.850045857', 'upper_storey_height': '3.204078838', 'storeys': '3', 'door_width': '1.849433350', 'door_height': '2.824946679', 'door_local_x': '0.000000000', 'door_local_z': '5.636413729', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=297
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

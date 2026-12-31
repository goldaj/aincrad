"""E09257 — Atelier des motifs circulaires en bois ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E09257', 'entrance_id': '109257', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+11', 'plan_x': '1109.760000000', 'plan_z': '3244.640000000', 'game_x': '3943.760009766', 'game_y': '0.063440003', 'game_z': '3026.639892578', 'angle_rad': '-0.575609614', 'sx': '1.271111067', 'sy': '1.069001675', 'sz': '0.962068949', 'threshold_x': '3946.441346741', 'threshold_z': '3030.771946411', 'outward_x': '0.544346273', 'outward_z': '0.838860617', 'shell_width': '21.151288155', 'shell_depth': '9.851586035', 'ground_storey_height': '4.093207412', 'upper_storey_height': '3.324595208', 'storeys': '2', 'door_width': '2.872711011', 'door_height': '2.931202592', 'door_local_x': '0.000000000', 'door_local_z': '4.925793018', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=306
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

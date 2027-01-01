"""E06899 — Atelier des tisserands de petits galons croisés ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E06899', 'entrance_id': '106899', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+10', 'plan_x': '-2075.840000000', 'plan_z': '2844.890000000', 'game_x': '758.159973145', 'game_y': '0.562439978', 'game_z': '2626.889892578', 'angle_rad': '-0.262497515', 'sx': '0.705555585', 'sy': '1.089917183', 'sz': '0.951724160', 'threshold_x': '759.424439392', 'threshold_z': '2631.595801086', 'outward_x': '0.259493321', 'outward_z': '0.965744902', 'shell_width': '11.740444928', 'shell_depth': '9.745655397', 'ground_storey_height': '3.913892604', 'upper_storey_height': '3.389642439', 'storeys': '3', 'door_width': '1.594555621', 'door_height': '2.988552916', 'door_local_x': '0.000000000', 'door_local_z': '4.872827699', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=122
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

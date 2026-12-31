"""E08874 — Atelier des répareurs de boucles de sacoche ; invention non canonique, recette métier v16."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v16 import construire_candidat,run
ROW={'origin': 'E08874', 'entrance_id': '108874', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-1025.920000000', 'plan_z': '3188.890000000', 'game_x': '1808.079956055', 'game_y': '0.140000001', 'game_z': '2970.889892578', 'angle_rad': '0.524995038', 'sx': '1.175555604', 'sy': '0.982722938', 'sz': '1.144827611', 'threshold_x': '1805.142112427', 'threshold_z': '2975.962018433', 'outward_x': '-0.501208711', 'outward_z': '0.865326429', 'shell_width': '19.561245244', 'shell_depth': '11.723034738', 'ground_storey_height': '3.528958071', 'upper_storey_height': '3.056268337', 'storeys': '3', 'door_width': '2.656755664', 'door_height': '2.694626296', 'door_local_x': '0.000000000', 'door_local_z': '5.861517369', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=289
ROLE_INDEX=22
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

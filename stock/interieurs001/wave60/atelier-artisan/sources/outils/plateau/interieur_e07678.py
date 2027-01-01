"""E07678 — Maison-atelier de jardinières à trois casiers et poignée ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E07678', 'entrance_id': '107678', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+09_+10', 'plan_x': '-502.760000000', 'plan_z': '2980.520000000', 'game_x': '2331.239990234', 'game_y': '0.399919987', 'game_z': '2762.520019531', 'angle_rad': '-2.825862604', 'sx': '1.064444448', 'sy': '1.071043134', 'sz': '0.847413792', 'threshold_x': '2332.587220459', 'threshold_z': '2758.395726013', 'outward_x': '0.310510517', 'outward_z': '-0.950569944', 'shell_width': '17.712355613', 'shell_depth': '8.677517226', 'ground_storey_height': '4.002488191', 'upper_storey_height': '3.330944146', 'storeys': '3', 'door_width': '2.405644452', 'door_height': '2.936800273', 'door_local_x': '0.000000000', 'door_local_z': '4.338758613', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=180
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

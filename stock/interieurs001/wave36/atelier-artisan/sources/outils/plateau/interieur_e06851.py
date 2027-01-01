"""E06851 — Maison-atelier de tressage des rubans à deux torsions ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E06851', 'entrance_id': '106851', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+10', 'plan_x': '-1377.940000000', 'plan_z': '2836.040000000', 'game_x': '1456.060058594', 'game_y': '0.569999993', 'game_z': '2618.040039062', 'angle_rad': '0.316253652', 'sx': '1.282222247', 'sy': '1.045523524', 'sz': '1.153448225', 'threshold_x': '1454.223351440', 'threshold_z': '2623.652816162', 'outward_x': '-0.311008196', 'outward_z': '0.950407230', 'shell_width': '21.336178198', 'shell_depth': '11.811309824', 'ground_storey_height': '3.907121410', 'upper_storey_height': '3.251578161', 'storeys': '3', 'door_width': '2.897822279', 'door_height': '2.866825504', 'door_local_x': '0.000000000', 'door_local_z': '5.905654912', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=171
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

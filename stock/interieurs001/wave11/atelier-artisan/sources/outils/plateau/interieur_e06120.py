"""E06120 — Atelier des petits supports de vaisselle ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E06120', 'entrance_id': '106120', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+09', 'plan_x': '946.670000000', 'plan_z': '2714.540000000', 'game_x': '3780.669921875', 'game_y': '0.723839939', 'game_z': '2496.540039062', 'angle_rad': '2.669131994', 'sx': '1.352222183', 'sy': '1.054210186', 'sz': '0.860344844', 'threshold_x': '3778.665315704', 'threshold_z': '2492.617632141', 'outward_x': '-0.455078758', 'outward_z': '-0.890451191', 'shell_width': '22.500977120', 'shell_depth': '8.809931204', 'ground_storey_height': '3.939583465', 'upper_storey_height': '3.278593678', 'storeys': '3', 'door_width': '3.056022133', 'door_height': '2.890644330', 'door_local_x': '0.000000000', 'door_local_z': '4.404965602', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=64
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

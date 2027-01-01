"""E06859 — Maison-atelier de pelotes avec étiquette et brin tendu ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E06859', 'entrance_id': '106859', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+13_+10', 'plan_x': '716.280000000', 'plan_z': '2837.170000000', 'game_x': '3550.280029297', 'game_y': '0.569999993', 'game_z': '2619.169921875', 'angle_rad': '2.637367037', 'sx': '1.117777758', 'sy': '1.056618929', 'sz': '1.259482802', 'threshold_x': '3547.164543152', 'threshold_z': '2613.523899536', 'outward_x': '-0.483129574', 'outward_z': '-0.875548865', 'shell_width': '18.599821901', 'shell_depth': '12.897103887', 'ground_storey_height': '4.045793879', 'upper_storey_height': '3.286084869', 'storeys': '2', 'door_width': '2.526177734', 'door_height': '2.897249103', 'door_local_x': '0.000000000', 'door_local_z': '6.448551944', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=190
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

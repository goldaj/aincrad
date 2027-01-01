"""E06985 — Maison-atelier de cadres à tissage à deux fuseaux ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E06985', 'entrance_id': '106985', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+10', 'plan_x': '1187.660000000', 'plan_z': '2859.540000000', 'game_x': '4021.659912109', 'game_y': '0.550000012', 'game_z': '2641.540039062', 'angle_rad': '2.956064159', 'sx': '1.433888843', 'sy': '0.984707594', 'sz': '0.870689635', 'threshold_x': '4020.837575455', 'threshold_z': '2637.158611145', 'outward_x': '-0.184465985', 'outward_z': '-0.982838899', 'shell_width': '23.859910341', 'shell_depth': '8.915861858', 'ground_storey_height': '3.770445377', 'upper_storey_height': '3.062440617', 'storeys': '2', 'door_width': '3.240588784', 'door_height': '2.700068223', 'door_local_x': '0.000000000', 'door_local_z': '4.457930929', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=111
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E07987 — Maison-atelier de préparation des petits brioches à tête ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E07987', 'entrance_id': '107987', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+03_+11', 'plan_x': '-2020.550000000', 'plan_z': '3041.590000000', 'game_x': '813.450012207', 'game_y': '0.319999993', 'game_z': '2823.590087891', 'angle_rad': '3.124139361', 'sx': '1.156666611', 'sy': '1.047139406', 'sz': '1.000000015', 'threshold_x': '813.360655890', 'threshold_z': '2818.470867615', 'outward_x': '-0.017452407', 'outward_z': '-0.999847695', 'shell_width': '19.246932408', 'shell_depth': '10.240000153', 'ground_storey_height': '4.009496786', 'upper_storey_height': '3.256603553', 'storeys': '2', 'door_width': '2.614066541', 'door_height': '2.871256252', 'door_local_x': '0.000000000', 'door_local_z': '5.120000077', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

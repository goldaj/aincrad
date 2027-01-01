"""E07001 — Maison-atelier de préparation des plis à tampon de cire en losange ; invention non canonique, recette métier v37."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v37 import construire_candidat,run
ROW={'origin': 'E07001', 'entrance_id': '107001', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+10', 'plan_x': '1373.830000000', 'plan_z': '2863.300000000', 'game_x': '4207.830078125', 'game_y': '0.539999962', 'game_z': '2645.300048828', 'angle_rad': '2.822197393', 'sx': '1.367777768', 'sy': '1.097155333', 'sz': '1.107758575', 'threshold_x': '4206.049199524', 'threshold_z': '2639.915169678', 'outward_x': '-0.313992463', 'outward_z': '-0.949425475', 'shell_width': '22.759822064', 'shell_depth': '11.343447810', 'ground_storey_height': '4.100069478', 'upper_storey_height': '3.412153084', 'storeys': '3', 'door_width': '3.091177756', 'door_height': '3.008399922', 'door_local_x': '0.000000000', 'door_local_z': '5.671723905', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=160
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

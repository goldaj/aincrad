"""E07002 — Maison-atelier de cadres à tissage à lignes en zigzag ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E07002', 'entrance_id': '107002', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+10', 'plan_x': '1850.030000000', 'plan_z': '2863.320000000', 'game_x': '4684.029785156', 'game_y': '0.539999962', 'game_z': '2645.320068359', 'angle_rad': '-2.848900941', 'sx': '1.285555584', 'sy': '1.026345968', 'sz': '0.831034504', 'threshold_x': '4685.257452621', 'threshold_z': '2641.246129456', 'outward_x': '0.288530503', 'outward_z': '-0.957470704', 'shell_width': '21.391644922', 'shell_depth': '8.509793322', 'ground_storey_height': '3.835454883', 'upper_storey_height': '3.191935961', 'storeys': '3', 'door_width': '2.905355620', 'door_height': '2.814240645', 'door_local_x': '0.000000000', 'door_local_z': '4.254896661', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=128
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

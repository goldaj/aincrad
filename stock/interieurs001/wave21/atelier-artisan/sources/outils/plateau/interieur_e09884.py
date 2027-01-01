"""E09884 — Maison-atelier des petits plateaux de repas domestiques ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E09884', 'entrance_id': '109884', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+12', 'plan_x': '-999.930000000', 'plan_z': '3336.750000000', 'game_x': '1834.069946289', 'game_y': '-0.049999997', 'game_z': '3118.750000000', 'angle_rad': '2.765997810', 'sx': '1.223333329', 'sy': '1.033603072', 'sz': '1.242241354', 'threshold_x': '1831.736831818', 'threshold_z': '3112.833101807', 'outward_x': '-0.366825971', 'outward_z': '-0.930289582', 'shell_width': '20.356266594', 'shell_depth': '12.720551461', 'ground_storey_height': '4.166453984', 'upper_storey_height': '3.214505554', 'storeys': '2', 'door_width': '2.764733324', 'door_height': '2.834139624', 'door_local_x': '0.000000000', 'door_local_z': '6.360275730', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=406
ROLE_INDEX=29
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

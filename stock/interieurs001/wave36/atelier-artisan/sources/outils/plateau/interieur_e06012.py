"""E06012 — Maison-atelier de montage des petites lanternes à cage à deux niveaux ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E06012', 'entrance_id': '106012', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+09', 'plan_x': '1298.470000000', 'plan_z': '2696.460000000', 'game_x': '4132.470214844', 'game_y': '0.746160030', 'game_z': '2478.459960938', 'angle_rad': '3.062354709', 'sx': '0.886666688', 'sy': '1.033730268', 'sz': '1.051724103', 'threshold_x': '4132.043978500', 'threshold_z': '2473.092029419', 'outward_x': '-0.079155053', 'outward_z': '-0.996862316', 'shell_width': '14.754133695', 'shell_depth': '10.769654815', 'ground_storey_height': '3.863050013', 'upper_storey_height': '3.214901135', 'storeys': '3', 'door_width': '2.003866716', 'door_height': '2.834488396', 'door_local_x': '0.000000000', 'door_local_z': '5.384827407', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=150
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

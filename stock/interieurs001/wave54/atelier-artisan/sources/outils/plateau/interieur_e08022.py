"""E08022 — Maison-atelier de petites gaines à anneaux d’angle ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E08022', 'entrance_id': '108022', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+04_+11', 'plan_x': '-1623.540000000', 'plan_z': '3047.060000000', 'game_x': '1210.459960938', 'game_y': '0.310000002', 'game_z': '2829.060058594', 'angle_rad': '-2.468419159', 'sx': '1.198333356', 'sy': '1.051225781', 'sz': '1.181034481', 'threshold_x': '1214.230021362', 'threshold_z': '2824.332310486', 'outward_x': '0.623470309', 'outward_z': '-0.781847027', 'shell_width': '19.940267036', 'shell_depth': '12.093793082', 'ground_storey_height': '4.025143517', 'upper_storey_height': '3.269312180', 'storeys': '2', 'door_width': '2.708233383', 'door_height': '2.882461093', 'door_local_x': '0.000000000', 'door_local_z': '6.046896541', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

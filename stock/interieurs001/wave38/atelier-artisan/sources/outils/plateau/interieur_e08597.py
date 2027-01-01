"""E08597 — Maison-atelier de montage des petites broches à trois perles et feuille ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E08597', 'entrance_id': '108597', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+16_+11', 'plan_x': '1262.640000000', 'plan_z': '3145.600000000', 'game_x': '4096.640136719', 'game_y': '0.189999998', 'game_z': '2927.600097656', 'angle_rad': '-0.119555056', 'sx': '1.139444399', 'sy': '0.979682088', 'sz': '0.868965536', 'threshold_x': '4097.170783272', 'threshold_z': '2932.017442627', 'outward_x': '0.119270451', 'outward_z': '0.992861803', 'shell_width': '18.960354805', 'shell_depth': '8.898207090', 'ground_storey_height': '3.518038378', 'upper_storey_height': '3.046811293', 'storeys': '3', 'door_width': '2.575144343', 'door_height': '2.686288285', 'door_local_x': '0.000000000', 'door_local_z': '4.449103545', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=336
ROLE_INDEX=25
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

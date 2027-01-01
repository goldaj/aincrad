"""E06637 — Maison-atelier de pliage de petits draps de toilette ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E06637', 'entrance_id': '106637', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+10', 'plan_x': '1183.180000000', 'plan_z': '2800.100000000', 'game_x': '4017.179931641', 'game_y': '0.620000005', 'game_z': '2582.100097656', 'angle_rad': '3.061482041', 'sx': '1.301111145', 'sy': '0.985460877', 'sz': '1.017241393', 'threshold_x': '4016.763139610', 'threshold_z': '2576.908525391', 'outward_x': '-0.080024952', 'outward_z': '-0.996792861', 'shell_width': '21.650489451', 'shell_depth': '10.416551864', 'ground_storey_height': '3.972392797', 'upper_storey_height': '3.064783329', 'storeys': '2', 'door_width': '2.940511187', 'door_height': '2.702133726', 'door_local_x': '0.000000000', 'door_local_z': '5.208275932', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=162
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

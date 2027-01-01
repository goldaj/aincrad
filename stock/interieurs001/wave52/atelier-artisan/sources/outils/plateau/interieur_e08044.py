"""E08044 — Maison-atelier de pots à fleurs à corolles en grappes ; invention non canonique, recette métier v52."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v52 import construire_candidat,run
ROW={'origin': 'E08044', 'entrance_id': '108044', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+11', 'plan_x': '-787.150000000', 'plan_z': '3050.610000000', 'game_x': '2046.849975586', 'game_y': '0.310000002', 'game_z': '2832.610107422', 'angle_rad': '-2.824989925', 'sx': '1.365555516', 'sy': '1.075340152', 'sz': '1.027586206', 'threshold_x': '2048.488010101', 'threshold_z': '2827.610357056', 'outward_x': '0.311339941', 'outward_z': '-0.950298606', 'shell_width': '22.722843792', 'shell_depth': '10.522482748', 'ground_storey_height': '3.861546485', 'upper_storey_height': '3.344307872', 'storeys': '3', 'door_width': '3.086155467', 'door_height': '2.948582696', 'door_local_x': '0.000000000', 'door_local_z': '5.261241374', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=266
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

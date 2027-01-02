"""E08974 — Maison-atelier de figurines de hiboux à deux oreilles courtes ; invention non canonique, recette métier v76."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v76 import construire_candidat,run
ROW={'origin': 'E08974', 'entrance_id': '108974', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+04_+11', 'plan_x': '-1582.540000000', 'plan_z': '3204.200000000', 'game_x': '1251.459960938', 'game_y': '0.115199998', 'game_z': '2986.199951172', 'angle_rad': '-2.927789816', 'sx': '1.067222205', 'sy': '1.068228483', 'sz': '0.850862094', 'threshold_x': '1252.384294662', 'threshold_z': '2981.942727966', 'outward_x': '0.212177676', 'outward_z': '-0.977231106', 'shell_width': '17.758577491', 'shell_depth': '8.712827843', 'ground_storey_height': '3.836008483', 'upper_storey_height': '3.322190583', 'storeys': '3', 'door_width': '2.411922183', 'door_height': '2.929082501', 'door_local_x': '0.000000000', 'door_local_z': '4.356413922', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=303
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

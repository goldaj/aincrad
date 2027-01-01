"""E05659 — Maison-atelier de montage de petites rosaces de poignée ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E05659', 'entrance_id': '105659', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+09', 'plan_x': '1693.960000000', 'plan_z': '2639.210000000', 'game_x': '4527.959960938', 'game_y': '0.819999993', 'game_z': '2421.209960938', 'angle_rad': '0.261450328', 'sx': '1.252222230', 'sy': '1.091622710', 'sz': '0.997413782', 'threshold_x': '4526.639956512', 'threshold_z': '2426.143171997', 'outward_x': '-0.258481863', 'outward_z': '0.966016111', 'shell_width': '20.836977902', 'shell_depth': '10.213517130', 'ground_storey_height': '4.079394068', 'upper_storey_height': '3.394946629', 'storeys': '3', 'door_width': '2.830022239', 'door_height': '2.993229471', 'door_local_x': '0.000000000', 'door_local_z': '5.106758565', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=66
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

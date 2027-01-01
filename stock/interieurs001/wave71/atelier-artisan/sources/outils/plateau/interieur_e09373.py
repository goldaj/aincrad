"""E09373 — Maison-atelier de porte-linges à tablette et deux diagonales ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E09373', 'entrance_id': '109373', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+11', 'plan_x': '-846.620000000', 'plan_z': '3261.370000000', 'game_x': '1987.380004883', 'game_y': '0.049999997', 'game_z': '3043.370117188', 'angle_rad': '0.419402614', 'sx': '1.059444444', 'sy': '1.060644388', 'sz': '1.262068916', 'threshold_x': '1984.748666382', 'threshold_z': '3049.271881714', 'outward_x': '-0.407214914', 'outward_z': '0.913332368', 'shell_width': '17.629155551', 'shell_depth': '12.923585699', 'ground_storey_height': '3.808773998', 'upper_storey_height': '3.298604047', 'storeys': '3', 'door_width': '2.394344444', 'door_height': '2.908286912', 'door_local_x': '0.000000000', 'door_local_z': '6.461792850', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=358
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

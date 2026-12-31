"""E07938 — Atelier des petits paniers de galettes ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E07938', 'entrance_id': '107938', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+03_+10', 'plan_x': '-1942.410000000', 'plan_z': '3031.030000000', 'game_x': '891.590026855', 'game_y': '0.329999983', 'game_z': '2813.030029297', 'angle_rad': '-2.541897506', 'sx': '1.114444459', 'sy': '1.035728693', 'sz': '0.851724141', 'threshold_x': '894.051237946', 'threshold_z': '2809.430132446', 'outward_x': '0.564390841', 'outward_z': '-0.825507709', 'shell_width': '18.544355804', 'shell_depth': '8.721655202', 'ground_storey_height': '3.719301737', 'upper_storey_height': '3.221116235', 'storeys': '3', 'door_width': '2.518644478', 'door_height': '2.839968076', 'door_local_x': '0.000000000', 'door_local_z': '4.360827601', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=290
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

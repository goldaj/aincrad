"""E05135 — Atelier des fabricants de casiers à trois coins ; invention non canonique, recette métier v17."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v17 import construire_candidat,run
ROW={'origin': 'E05135', 'entrance_id': '105135', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+09', 'plan_x': '-1005.010000000', 'plan_z': '2555.900000000', 'game_x': '1828.989990234', 'game_y': '0.919999957', 'game_z': '2337.899902344', 'angle_rad': '-0.659210883', 'sx': '0.942777763', 'sy': '1.036683321', 'sz': '0.935344826', 'threshold_x': '1831.923199158', 'threshold_z': '2341.685463867', 'outward_x': '0.612493265', 'outward_z': '0.790475807', 'shell_width': '15.687821983', 'shell_depth': '9.577931016', 'ground_storey_height': '3.722729806', 'upper_storey_height': '3.224085128', 'storeys': '3', 'door_width': '2.130677745', 'door_height': '2.842585666', 'door_local_x': '0.000000000', 'door_local_z': '4.788965508', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=102
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

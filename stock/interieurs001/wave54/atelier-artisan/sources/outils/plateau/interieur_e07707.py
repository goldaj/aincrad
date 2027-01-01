"""E07707 — Maison-atelier de gâteaux à perles en quatre paires ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E07707', 'entrance_id': '107707', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+10', 'plan_x': '1258.320000000', 'plan_z': '2987.240000000', 'game_x': '4092.320068359', 'game_y': '0.383039981', 'game_z': '2769.239990234', 'angle_rad': '-0.220784138', 'sx': '1.419444460', 'sy': '1.085142851', 'sz': '0.981896525', 'threshold_x': '4093.421023178', 'threshold_z': '2774.145267639', 'outward_x': '0.218994795', 'outward_z': '0.975726027', 'shell_width': '23.619555821', 'shell_depth': '10.054620417', 'ground_storey_height': '4.155011976', 'upper_storey_height': '3.374794266', 'storeys': '2', 'door_width': '3.207944480', 'door_height': '2.975461697', 'door_local_x': '0.000000000', 'door_local_z': '5.027310208', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=253
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E07758 — Maison-atelier de préparation de godets à fleurs en boutons ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E07758', 'entrance_id': '107758', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+10', 'plan_x': '-2375.000000000', 'plan_z': '2997.750000000', 'game_x': '459.000000000', 'game_y': '0.370000005', 'game_z': '2779.750000000', 'angle_rad': '-2.826909790', 'sx': '0.781666683', 'sy': '0.936908901', 'sz': '1.177586248', 'threshold_x': '460.866140137', 'threshold_z': '2774.016826782', 'outward_x': '0.309514923', 'outward_z': '-0.950894585', 'shell_width': '13.006933601', 'shell_depth': '12.058483181', 'ground_storey_height': '3.587424181', 'upper_storey_height': '2.913786681', 'storeys': '2', 'door_width': '1.766566703', 'door_height': '2.569004206', 'door_local_x': '0.000000000', 'door_local_z': '6.029241590', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=260
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

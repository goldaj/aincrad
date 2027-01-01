"""E07579 — Atelier des petits sachets de correspondance ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E07579', 'entrance_id': '107579', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+16_+10', 'plan_x': '1297.310000000', 'plan_z': '2963.280000000', 'game_x': '4131.310058594', 'game_y': '0.418879986', 'game_z': '2745.280029297', 'angle_rad': '-0.225671083', 'sx': '0.781666651', 'sy': '0.953299463', 'sz': '1.091379348', 'threshold_x': '4132.560401230', 'threshold_z': '2750.726206665', 'outward_x': '0.223760480', 'outward_z': '0.974644165', 'shell_width': '13.006933077', 'shell_depth': '11.175724519', 'ground_storey_height': '3.562480092', 'upper_storey_height': '2.964761329', 'storeys': '3', 'door_width': '1.766566632', 'door_height': '2.613947127', 'door_local_x': '0.000000000', 'door_local_z': '5.587862260', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=156
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

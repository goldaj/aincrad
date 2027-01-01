"""E08693 — Maison-atelier de figurines de petits renards couchés ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E08693', 'entrance_id': '108693', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+11', 'plan_x': '-1217.900000000', 'plan_z': '3161.040000000', 'game_x': '1616.099975586', 'game_y': '0.170000002', 'game_z': '2943.040039062', 'angle_rad': '-0.121474917', 'sx': '1.079444486', 'sy': '1.023390293', 'sz': '0.882758602', 'threshold_x': '1616.647659416', 'threshold_z': '2947.526457214', 'outward_x': '0.121176387', 'outward_z': '0.992630990', 'shell_width': '17.961956248', 'shell_depth': '9.039448083', 'ground_storey_height': '3.674994543', 'upper_storey_height': '3.182743812', 'storeys': '3', 'door_width': '2.439544539', 'door_height': '2.806136184', 'door_local_x': '0.000000000', 'door_local_z': '4.519724041', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=313
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

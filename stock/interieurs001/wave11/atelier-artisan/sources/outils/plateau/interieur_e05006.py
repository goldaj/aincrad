"""E05006 — Atelier des petits présentoirs d’objets ; invention non canonique, recette métier v11."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v11 import construire_candidat,run
ROW={'origin': 'E05006', 'entrance_id': '105006', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+09', 'plan_x': '-1316.330000000', 'plan_z': '2535.680000000', 'game_x': '1517.670043945', 'game_y': '0.939999998', 'game_z': '2317.679931641', 'angle_rad': '0.438077641', 'sx': '0.917777749', 'sy': '1.018373847', 'sz': '1.208620720', 'threshold_x': '1515.045039368', 'threshold_z': '2323.283716431', 'outward_x': '-0.424199422', 'outward_z': '0.905568799', 'shell_width': '15.271821751', 'shell_depth': '12.376276178', 'ground_storey_height': '4.105064977', 'upper_storey_height': '3.167142664', 'storeys': '2', 'door_width': '2.074177714', 'door_height': '2.792381088', 'door_local_x': '0.000000000', 'door_local_z': '6.188138089', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=59
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

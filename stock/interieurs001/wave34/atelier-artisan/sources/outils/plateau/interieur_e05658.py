"""E05658 — Maison-atelier de montage de petites caisses de tiroirs à deux boutons ; invention non canonique, recette métier v34."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v34 import construire_candidat,run
ROW={'origin': 'E05658', 'entrance_id': '105658', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+09', 'plan_x': '-1158.540000000', 'plan_z': '2639.180000000', 'game_x': '1675.459960938', 'game_y': '0.819999993', 'game_z': '2421.179931641', 'angle_rad': '-3.122917629', 'sx': '1.093333277', 'sy': '1.114678264', 'sz': '1.124137918', 'threshold_x': '1675.567440395', 'threshold_z': '2415.425349121', 'outward_x': '0.018673939', 'outward_z': '-0.999825627', 'shell_width': '18.193065724', 'shell_depth': '11.511172279', 'ground_storey_height': '4.002809645', 'upper_storey_height': '3.466649400', 'storeys': '3', 'door_width': '2.470933205', 'door_height': '3.056447799', 'door_local_x': '0.000000000', 'door_local_z': '5.755586139', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=54
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

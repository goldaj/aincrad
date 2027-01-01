"""E07559 — Maison-atelier de préparation des plis à rabats étroits ; invention non canonique, recette métier v45."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v45 import construire_candidat,run
ROW={'origin': 'E07559', 'entrance_id': '107559', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+10', 'plan_x': '-874.840000000', 'plan_z': '2958.960000000', 'game_x': '1959.160034180', 'game_y': '0.419999987', 'game_z': '2740.959960938', 'angle_rad': '0.459894280', 'sx': '1.384999981', 'sy': '1.034395695', 'sz': '0.943103452', 'threshold_x': '1957.016804047', 'threshold_z': '2745.286947021', 'outward_x': '-0.443853374', 'outward_z': '0.896099427', 'shell_width': '23.046399682', 'shell_depth': '9.657379349', 'ground_storey_height': '4.169649045', 'upper_storey_height': '3.216970611', 'storeys': '2', 'door_width': '3.130099957', 'door_height': '2.836312995', 'door_local_x': '0.000000000', 'door_local_z': '4.828689675', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=233
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

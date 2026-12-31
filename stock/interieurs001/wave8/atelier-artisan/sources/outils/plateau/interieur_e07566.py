"""E07566 — Atelier des housses de carnet ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E07566', 'entrance_id': '107566', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+06_+10', 'plan_x': '-1061.120000000', 'plan_z': '2960.030000000', 'game_x': '1772.880004883', 'game_y': '0.419999987', 'game_z': '2742.030029297', 'angle_rad': '2.702467816', 'sx': '1.132777766', 'sy': '1.104801774', 'sz': '0.822413814', 'threshold_x': '1771.089811401', 'threshold_z': '2738.218770142', 'outward_x': '-0.425147497', 'outward_z': '-0.905124083', 'shell_width': '18.849422027', 'shell_depth': '8.421517452', 'ground_storey_height': '4.128644230', 'upper_storey_height': '3.435933517', 'storeys': '3', 'door_width': '2.560077751', 'door_height': '3.029366464', 'door_local_x': '0.000000000', 'door_local_z': '4.210758726', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=121
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

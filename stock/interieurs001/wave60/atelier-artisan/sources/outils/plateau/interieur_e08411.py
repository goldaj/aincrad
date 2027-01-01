"""E08411 — Maison-atelier de pains ovales à motif de trois feuilles ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E08411', 'entrance_id': '108411', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+08_+11', 'plan_x': '-669.750000000', 'plan_z': '3115.690000000', 'game_x': '2164.250000000', 'game_y': '0.229239985', 'game_z': '2897.689941406', 'angle_rad': '-2.828480597', 'sx': '1.046666661', 'sy': '1.106659651', 'sz': '0.893965490', 'threshold_x': '2165.659843445', 'threshold_z': '2893.335378723', 'outward_x': '0.308020870', 'outward_z': '-0.951379600', 'shell_width': '17.416533232', 'shell_depth': '9.154206618', 'ground_storey_height': '3.974014806', 'upper_storey_height': '3.441711514', 'storeys': '3', 'door_width': '2.365466653', 'door_height': '3.034460763', 'door_local_x': '0.000000000', 'door_local_z': '4.577103309', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=267
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

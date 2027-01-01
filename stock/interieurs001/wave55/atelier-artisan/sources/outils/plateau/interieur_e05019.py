"""E05019 — Maison-atelier de petites étagères à deux renforts obliques ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E05019', 'entrance_id': '105019', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+09', 'plan_x': '1977.740000000', 'plan_z': '2538.030000000', 'game_x': '4811.740234375', 'game_y': '0.939999998', 'game_z': '2320.030029297', 'angle_rad': '2.679603988', 'sx': '0.902222196', 'sy': '1.132799149', 'sz': '1.027586198', 'threshold_x': '4809.395145721', 'threshold_z': '2315.320335083', 'outward_x': '-0.445729177', 'outward_z': '-0.895167862', 'shell_width': '15.012977340', 'shell_depth': '10.522482669', 'ground_storey_height': '4.067881742', 'upper_storey_height': '3.523005352', 'storeys': '3', 'door_width': '2.039022163', 'door_height': '3.106135265', 'door_local_x': '0.000000000', 'door_local_z': '5.261241335', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=72
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

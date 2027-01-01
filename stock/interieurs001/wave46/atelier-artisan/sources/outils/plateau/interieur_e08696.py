"""E08696 — Maison-atelier de montage des étuis à bride et bouton déporté ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E08696', 'entrance_id': '108696', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+18_+11', 'plan_x': '1969.110000000', 'plan_z': '3161.390000000', 'game_x': '4803.109863281', 'game_y': '0.170000002', 'game_z': '2943.389892578', 'angle_rad': '-2.743832107', 'sx': '0.816666678', 'sy': '1.018971920', 'sz': '0.949999993', 'threshold_x': '4804.993956451', 'threshold_z': '2938.905621338', 'outward_x': '0.387354695', 'outward_z': '-0.921930768', 'shell_width': '13.589333517', 'shell_depth': '9.727999924', 'ground_storey_height': '3.901643482', 'upper_storey_height': '3.169002671', 'storeys': '2', 'door_width': '1.845666692', 'door_height': '2.794021005', 'door_local_x': '0.000000000', 'door_local_z': '4.863999962', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=294
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

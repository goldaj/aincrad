"""E07977 — Maison-atelier de jardinières à casiers en deux chevrons et bordure ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E07977', 'entrance_id': '107977', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+15_+11', 'plan_x': '1255.460000000', 'plan_z': '3039.080000000', 'game_x': '4089.459960938', 'game_y': '0.319999993', 'game_z': '2821.080078125', 'angle_rad': '2.933549399', 'sx': '1.426666640', 'sy': '1.117958665', 'sz': '0.972413790', 'threshold_x': '4088.431619568', 'threshold_z': '2816.208676758', 'outward_x': '-0.206545744', 'outward_z': '-0.978436945', 'shell_width': '23.739732890', 'shell_depth': '9.957517211', 'ground_storey_height': '4.014589566', 'upper_storey_height': '3.476851448', 'storeys': '3', 'door_width': '3.224266606', 'door_height': '3.065442659', 'door_local_x': '0.000000000', 'door_local_z': '4.978758606', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=188
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

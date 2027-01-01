"""E05185 — Maison-atelier de montage de petits bancs à deux jambes en V ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E05185', 'entrance_id': '105185', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+06_+09', 'plan_x': '-1152.530000000', 'plan_z': '2563.640000000', 'game_x': '1681.469970703', 'game_y': '0.917439938', 'game_z': '2345.639892578', 'angle_rad': '-0.687485198', 'sx': '0.752222219', 'sy': '1.128257394', 'sz': '0.850000005', 'threshold_x': '1684.231730957', 'threshold_z': '2349.003311157', 'outward_x': '0.634595640', 'outward_z': '0.772844340', 'shell_width': '12.516977723', 'shell_depth': '8.704000055', 'ground_storey_height': '4.051572301', 'upper_storey_height': '3.508880495', 'storeys': '3', 'door_width': '1.700022215', 'door_height': '3.093681774', 'door_local_x': '0.000000000', 'door_local_z': '4.352000027', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=44
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

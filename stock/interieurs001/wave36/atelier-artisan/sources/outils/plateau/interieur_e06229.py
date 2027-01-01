"""E06229 — Maison-atelier de montage des petites coupes à manche court ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E06229', 'entrance_id': '106229', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+15_+09', 'plan_x': '1193.610000000', 'plan_z': '2732.550000000', 'game_x': '4027.610107422', 'game_y': '0.701799989', 'game_z': '2514.550048828', 'angle_rad': '-0.187273825', 'sx': '1.008888876', 'sy': '0.995179713', 'sz': '1.220689636', 'threshold_x': '4028.773726349', 'threshold_z': '2520.690702515', 'outward_x': '0.186181081', 'outward_z': '0.982515448', 'shell_width': '16.787910894', 'shell_depth': '12.499861872', 'ground_storey_height': '3.718986587', 'upper_storey_height': '3.095008907', 'storeys': '3', 'door_width': '2.280088859', 'door_height': '2.728782772', 'door_local_x': '0.000000000', 'door_local_z': '6.249930936', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=98
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

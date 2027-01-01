"""E07310 — Maison-atelier de montage des petites pelotes dans un berceau ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E07310', 'entrance_id': '107310', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+02_+10', 'plan_x': '-2176.310000000', 'plan_z': '2916.710000000', 'game_x': '657.690002441', 'game_y': '0.469999999', 'game_z': '2698.709960938', 'angle_rad': '-3.128328151', 'sx': '1.163333356', 'sy': '0.984303772', 'sz': '1.199999995', 'threshold_x': '657.771497154', 'threshold_z': '2692.566501465', 'outward_x': '0.013264113', 'outward_z': '-0.999912028', 'shell_width': '19.357867048', 'shell_depth': '12.287999948', 'ground_storey_height': '3.967728507', 'upper_storey_height': '3.061184732', 'storeys': '2', 'door_width': '2.629133385', 'door_height': '2.698960944', 'door_local_x': '0.000000000', 'door_local_z': '6.143999974', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=156
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E05730 — Maison-atelier de montage de petits coffrets à casiers amovibles ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E05730', 'entrance_id': '105730', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+18_+09', 'plan_x': '1889.160000000', 'plan_z': '2650.650000000', 'game_x': '4723.160156250', 'game_y': '0.809400022', 'game_z': '2432.649902344', 'angle_rad': '0.293040800', 'sx': '0.704999975', 'sy': '1.037593961', 'sz': '1.125862014', 'threshold_x': '4721.495020599', 'threshold_z': '2438.168578491', 'outward_x': '-0.288864727', 'outward_z': '0.957369923', 'shell_width': '11.731199582', 'shell_depth': '11.528827027', 'ground_storey_height': '4.182541256', 'upper_storey_height': '3.226917218', 'storeys': '2', 'door_width': '1.593299943', 'door_height': '2.845082640', 'door_local_x': '0.000000000', 'door_local_z': '5.764413514', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=29
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

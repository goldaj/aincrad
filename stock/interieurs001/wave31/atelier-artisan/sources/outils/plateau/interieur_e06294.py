"""E06294 — Maison-atelier de montage de petites coupes à anse à droite ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E06294', 'entrance_id': '106294', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+07_+09', 'plan_x': '-978.240000000', 'plan_z': '2743.660000000', 'game_x': '1855.760009766', 'game_y': '0.687359989', 'game_z': '2525.659912109', 'angle_rad': '0.108210416', 'sx': '0.918333325', 'sy': '0.949573457', 'sz': '0.904310373', 'threshold_x': '1855.259965286', 'threshold_z': '2530.262899780', 'outward_x': '-0.107999358', 'outward_z': '0.994150964', 'shell_width': '15.281066524', 'shell_depth': '9.260138224', 'ground_storey_height': '3.827730606', 'upper_storey_height': '2.953173452', 'storeys': '2', 'door_width': '2.075433314', 'door_height': '2.603730420', 'door_local_x': '0.000000000', 'door_local_z': '4.630069112', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=163
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

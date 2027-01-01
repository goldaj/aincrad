"""E05243 — Maison-atelier de tournage de pieds de porte-plume ; invention non canonique, recette métier v27."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v27 import construire_candidat,run
ROW={'origin': 'E05243', 'entrance_id': '105243', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+18_+09', 'plan_x': '1947.230000000', 'plan_z': '2571.940000000', 'game_x': '4781.229980469', 'game_y': '0.904239953', 'game_z': '2353.939941406', 'angle_rad': '0.260926730', 'sx': '0.707777770', 'sy': '1.076032519', 'sz': '0.972413766', 'threshold_x': '4779.945580139', 'threshold_z': '2358.750175476', 'outward_x': '-0.257976024', 'outward_z': '0.966151319', 'shell_width': '11.777422100', 'shell_depth': '9.957516962', 'ground_storey_height': '3.864032777', 'upper_storey_height': '3.346461135', 'storeys': '3', 'door_width': '1.599577761', 'door_height': '2.950481168', 'door_local_x': '0.000000000', 'door_local_z': '4.978758481', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=16
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E05895 — Maison-atelier de glaçage de vases à double épaulement ; invention non canonique, recette métier v50."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v50 import construire_candidat,run
ROW={'origin': 'E05895', 'entrance_id': '105895', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+16_+09', 'plan_x': '1417.240000000', 'plan_z': '2677.780000000', 'game_x': '4251.240234375', 'game_y': '0.769999981', 'game_z': '2459.780029297', 'angle_rad': '-0.127409035', 'sx': '1.388888906', 'sy': '0.975203335', 'sz': '1.081896526', 'threshold_x': '4251.944084702', 'threshold_z': '2465.274440308', 'outward_x': '0.127064608', 'outward_z': '0.991894443', 'shell_width': '23.111111397', 'shell_depth': '11.078620426', 'ground_storey_height': '3.734053571', 'upper_storey_height': '3.032882373', 'storeys': '2', 'door_width': '3.138888928', 'door_height': '2.674007545', 'door_local_x': '0.000000000', 'door_local_z': '5.539310213', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=141
ROLE_INDEX=6
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

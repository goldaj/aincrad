"""E05891 — Maison-atelier de supports pour lampes à tige courbe double ; invention non canonique, recette métier v73."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v73 import construire_candidat,run
ROW={'origin': 'E05891', 'entrance_id': '105891', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+09', 'plan_x': '1673.710000000', 'plan_z': '2677.380000000', 'game_x': '4507.709960938', 'game_y': '0.769999981', 'game_z': '2459.379882812', 'angle_rad': '-2.853613335', 'sx': '0.766666679', 'sy': '1.120532155', 'sz': '1.174137968', 'threshold_x': '4509.417343597', 'threshold_z': '2453.615855103', 'outward_x': '0.284015337', 'outward_z': '-0.958819737', 'shell_width': '12.757333535', 'shell_depth': '12.023172791', 'ground_storey_height': '4.023830969', 'upper_storey_height': '3.484855002', 'storeys': '3', 'door_width': '1.732666694', 'door_height': '3.072499169', 'door_local_x': '0.000000000', 'door_local_z': '6.011586395', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=104
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

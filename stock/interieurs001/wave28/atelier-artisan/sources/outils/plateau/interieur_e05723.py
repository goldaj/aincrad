"""E05723 — Maison-atelier de finition de petits bougeoirs à plateau carré ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E05723', 'entrance_id': '105723', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+08_+09', 'plan_x': '-767.940000000', 'plan_z': '2650.010000000', 'game_x': '2066.060058594', 'game_y': '0.810000002', 'game_z': '2432.010009766', 'angle_rad': '-2.761983536', 'sx': '1.005000022', 'sy': '1.039216876', 'sz': '0.956034487', 'threshold_x': '2067.873898926', 'threshold_z': '2427.463583069', 'outward_x': '0.370557442', 'outward_z': '-0.928809551', 'shell_width': '16.723200372', 'shell_depth': '9.789793146', 'ground_storey_height': '4.189083227', 'upper_storey_height': '3.231964484', 'storeys': '2', 'door_width': '2.271300051', 'door_height': '2.849532674', 'door_local_x': '0.000000000', 'door_local_z': '4.894896573', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=55
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

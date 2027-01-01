"""E09353 — Maison-atelier de sculpture de petits canards en bois ; invention non canonique, recette métier v29."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v29 import construire_candidat,run
ROW={'origin': 'E09353', 'entrance_id': '109353', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+11', 'plan_x': '-2554.520000000', 'plan_z': '3259.140000000', 'game_x': '279.480010986', 'game_y': '0.049999997', 'game_z': '3041.139892578', 'angle_rad': '0.555363774', 'sx': '1.408333281', 'sy': '1.109108448', 'sz': '1.031034490', 'threshold_x': '276.696699829', 'threshold_z': '3045.625416870', 'outward_x': '-0.527252437', 'outward_z': '0.849708696', 'shell_width': '23.434665798', 'shell_depth': '10.557793173', 'ground_storey_height': '4.144738270', 'upper_storey_height': '3.449327273', 'storeys': '3', 'door_width': '3.182833215', 'door_height': '3.041175364', 'door_local_x': '0.000000000', 'door_local_z': '5.278896587', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=305
ROLE_INDEX=24
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

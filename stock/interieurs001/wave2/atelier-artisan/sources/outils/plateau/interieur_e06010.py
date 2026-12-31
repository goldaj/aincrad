"""E06010 — Enveloppes de guilde ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E06010', 'entrance_id': '106010', 'model': 'Rue4', 'bank': 'ville', 'role_hint': 'Livre', 'roof': 'rouge', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+09_+09', 'plan_x': '-390.390000000', 'plan_z': '2696.080000000', 'game_x': '2443.610107422', 'game_y': '0.747680008', 'game_z': '2478.080078125', 'angle_rad': '-2.490061252', 'sx': '1.131111125', 'sy': '0.989577949', 'sz': '0.871551720', 'threshold_x': '2446.316094971', 'threshold_z': '2474.531817627', 'outward_x': '0.606404820', 'outward_z': '-0.795156082', 'shell_width': '18.821689121', 'shell_depth': '8.924689614', 'ground_storey_height': '3.913780788', 'upper_storey_height': '3.077587422', 'storeys': '2', 'door_width': '2.101604470', 'door_height': '2.641183546', 'door_local_x': '0.000000000', 'door_local_z': '4.462344807', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=137
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

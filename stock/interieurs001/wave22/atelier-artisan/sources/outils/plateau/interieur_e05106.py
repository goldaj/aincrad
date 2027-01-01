"""E05106 — Maison-atelier des tourneurs de gobelets en bois ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E05106', 'entrance_id': '105106', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+11_+09', 'plan_x': '26.360000000', 'plan_z': '2551.010000000', 'game_x': '2860.360107422', 'game_y': '0.930000007', 'game_z': '2333.010009766', 'angle_rad': '-0.532499970', 'sx': '1.002777797', 'sy': '1.071102619', 'sz': '1.068965524', 'threshold_x': '2863.138740540', 'threshold_z': '2337.725310364', 'outward_x': '0.507688751', 'outward_z': '0.861540558', 'shell_width': '16.686222534', 'shell_depth': '10.946206966', 'ground_storey_height': '3.846329505', 'upper_storey_height': '3.331129146', 'storeys': '3', 'door_width': '2.266277820', 'door_height': '2.936963382', 'door_local_x': '0.000000000', 'door_local_z': '5.473103483', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=73
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E08157 — Maison-atelier de pains ovales à deux entailles décalées ; invention non canonique, recette métier v71."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v71 import construire_candidat,run
ROW={'origin': 'E08157', 'entrance_id': '108157', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+11', 'plan_x': '-1244.010000000', 'plan_z': '3070.890000000', 'game_x': '1589.989990234', 'game_y': '0.288439989', 'game_z': '2852.889892578', 'angle_rad': '-0.093549652', 'sx': '0.959999997', 'sy': '1.106187940', 'sz': '1.187068999', 'threshold_x': '1590.557736702', 'threshold_z': '2858.941110229', 'outward_x': '0.093413261', 'outward_z': '0.995627422', 'shell_width': '15.974399945', 'shell_depth': '12.155586554', 'ground_storey_height': '3.972320891', 'upper_storey_height': '3.440244492', 'storeys': '3', 'door_width': '2.169599992', 'door_height': '3.033167331', 'door_local_x': '0.000000000', 'door_local_z': '6.077793277', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=207
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

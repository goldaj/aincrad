"""E09627 — Maison-atelier de montage des boîtes de rangement à deux tablettes ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E09627', 'entrance_id': '109627', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+09_+12', 'plan_x': '-514.890000000', 'plan_z': '3295.860000000', 'game_x': '2319.110107422', 'game_y': '0.000000000', 'game_z': '3077.860107422', 'angle_rad': '-2.794621204', 'sx': '0.708333331', 'sy': '1.085931301', 'sz': '1.061206912', 'threshold_x': '2320.957735138', 'threshold_z': '3072.750520020', 'outward_x': '0.340051302', 'outward_z': '-0.940406887', 'shell_width': '11.786666628', 'shell_depth': '10.866758781', 'ground_storey_height': '4.058125272', 'upper_storey_height': '3.377246346', 'storeys': '3', 'door_width': '1.600833328', 'door_height': '2.977623628', 'door_local_x': '0.000000000', 'door_local_z': '5.433379390', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=321
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

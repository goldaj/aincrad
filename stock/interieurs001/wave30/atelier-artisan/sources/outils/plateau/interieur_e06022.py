"""E06022 — Maison-atelier de montage des petits chandeliers à couronne ; invention non canonique, recette métier v30."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v30 import construire_candidat,run
ROW={'origin': 'E06022', 'entrance_id': '106022', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+09', 'plan_x': '2342.230000000', 'plan_z': '2698.260000000', 'game_x': '5176.229980469', 'game_y': '0.740000010', 'game_z': '2480.260009766', 'angle_rad': '0.264591916', 'sx': '0.976111120', 'sy': '1.030523419', 'sz': '1.137068970', 'threshold_x': '5174.707491913', 'threshold_z': '2485.879200439', 'outward_x': '-0.261515407', 'outward_z': '0.965199302', 'shell_width': '16.242489037', 'shell_depth': '11.643586257', 'ground_storey_height': '4.154039904', 'upper_storey_height': '3.204927834', 'storeys': '2', 'door_width': '2.206011131', 'door_height': '2.825695216', 'door_local_x': '0.000000000', 'door_local_z': '5.821793129', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=63
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

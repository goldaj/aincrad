"""E09693 — Maison-atelier de montage des supports de linge et petite corbeille ; invention non canonique, recette métier v33."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v33 import construire_candidat,run
ROW={'origin': 'E09693', 'entrance_id': '109693', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+00_+12', 'plan_x': '-2591.220000000', 'plan_z': '3306.380000000', 'game_x': '242.779998779', 'game_y': '-0.010000000', 'game_z': '3088.379882812', 'angle_rad': '-2.636668893', 'sx': '0.800000001', 'sy': '1.077011108', 'sz': '1.210344866', 'threshold_x': '245.777723389', 'threshold_z': '3082.956228027', 'outward_x': '0.483740717', 'outward_z': '-0.875211357', 'shell_width': '13.312000018', 'shell_depth': '12.393931428', 'ground_storey_height': '3.867546890', 'upper_storey_height': '3.349504547', 'storeys': '3', 'door_width': '1.808000002', 'door_height': '2.953164459', 'door_local_x': '0.000000000', 'door_local_z': '6.196965714', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=398
ROLE_INDEX=28
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

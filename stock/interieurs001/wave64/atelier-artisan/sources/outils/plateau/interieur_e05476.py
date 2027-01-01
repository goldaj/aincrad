"""E05476 — Maison-atelier de coffrets à couvercle à deux motifs ronds ; invention non canonique, recette métier v64."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v64 import construire_candidat,run
ROW={'origin': 'E05476', 'entrance_id': '105476', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+19_+09', 'plan_x': '2211.290000000', 'plan_z': '2610.380000000', 'game_x': '5045.290039062', 'game_y': '0.859999955', 'game_z': '2392.379882812', 'angle_rad': '0.175231056', 'sx': '0.900555557', 'sy': '1.147255421', 'sz': '1.130172467', 'threshold_x': '5044.281248779', 'threshold_z': '2398.077753296', 'outward_x': '-0.174335660', 'outward_z': '0.984686284', 'shell_width': '14.985244474', 'shell_depth': '11.572966064', 'ground_storey_height': '4.119794216', 'upper_storey_height': '3.567964358', 'storeys': '3', 'door_width': '2.035255560', 'door_height': '3.145774364', 'door_local_x': '0.000000000', 'door_local_z': '5.786483032', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=55
ROLE_INDEX=1
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E09766 — Maison-atelier de montage des petites maquettes décoratives de pont ; invention non canonique, recette métier v35."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v35 import construire_candidat,run
ROW={'origin': 'E09766', 'entrance_id': '109766', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+05_+12', 'plan_x': '-1442.120000000', 'plan_z': '3317.450000000', 'game_x': '1391.880004883', 'game_y': '-0.020000000', 'game_z': '3099.449951172', 'angle_rad': '2.860594642', 'sx': '1.157222238', 'sy': '1.106309056', 'sz': '1.213793161', 'threshold_x': '1390.156599426', 'threshold_z': '3093.479072876', 'outward_x': '-0.277314655', 'outward_z': '-0.960779154', 'shell_width': '19.256178048', 'shell_depth': '12.429241971', 'ground_storey_height': '3.972755821', 'upper_storey_height': '3.440621165', 'storeys': '3', 'door_width': '2.615322259', 'door_height': '3.033499432', 'door_local_x': '0.000000000', 'door_local_z': '6.214620985', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=352
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

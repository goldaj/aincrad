"""E06806 — Atelier des bols à motifs géométriques ; invention non canonique, recette métier v8."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v8 import construire_candidat,run
ROW={'origin': 'E06806', 'entrance_id': '106806', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+02_+10', 'plan_x': '-2216.120000000', 'plan_z': '2827.800000000', 'game_x': '617.880004883', 'game_y': '0.580799997', 'game_z': '2609.800048828', 'angle_rad': '3.129549881', 'sx': '0.914444416', 'sy': '1.111855268', 'sz': '1.018103397', 'threshold_x': '617.817231169', 'threshold_z': '2604.587737427', 'outward_x': '-0.012042481', 'outward_z': '-0.999927487', 'shell_width': '15.216355082', 'shell_depth': '10.425378781', 'ground_storey_height': '3.992672269', 'upper_storey_height': '3.457869885', 'storeys': '3', 'door_width': '2.066644380', 'door_height': '3.048707146', 'door_local_x': '0.000000000', 'door_local_z': '5.212689391', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=104
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E07054 — Maison-atelier de fuseaux à deux embouts évasés ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E07054', 'entrance_id': '107054', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+10', 'plan_x': '-2416.750000000', 'plan_z': '2871.650000000', 'game_x': '417.250000000', 'game_y': '0.529999971', 'game_z': '2653.649902344', 'angle_rad': '0.237015710', 'sx': '1.025555541', 'sy': '1.049262524', 'sz': '0.993965498', 'threshold_x': '416.055064163', 'threshold_z': '2658.596729736', 'outward_x': '-0.234802818', 'outward_z': '0.972043022', 'shell_width': '17.065244207', 'shell_depth': '10.178206700', 'ground_storey_height': '3.767901722', 'upper_storey_height': '3.263206449', 'storeys': '3', 'door_width': '2.317755523', 'door_height': '2.877077840', 'door_local_x': '0.000000000', 'door_local_z': '5.089103350', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=191
ROLE_INDEX=11
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

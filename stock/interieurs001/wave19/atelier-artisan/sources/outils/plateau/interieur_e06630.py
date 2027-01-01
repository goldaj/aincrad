"""E06630 — Atelier des coupelles à double bec ; invention non canonique, recette métier v19."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v19 import construire_candidat,run
ROW={'origin': 'E06630', 'entrance_id': '106630', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+10', 'plan_x': '355.030000000', 'plan_z': '2799.180000000', 'game_x': '3189.030029297', 'game_y': '0.620000005', 'game_z': '2581.179931641', 'angle_rad': '2.656565646', 'sx': '1.138888878', 'sy': '1.009802938', 'sz': '1.244827562', 'threshold_x': '3186.058489990', 'threshold_z': '2575.541520996', 'outward_x': '-0.466232252', 'outward_z': '-0.884662358', 'shell_width': '18.951110925', 'shell_depth': '12.747034235', 'ground_storey_height': '3.773633577', 'upper_storey_height': '3.140487136', 'storeys': '3', 'door_width': '2.573888864', 'door_height': '2.768879655', 'door_local_x': '0.000000000', 'door_local_z': '6.373517118', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=122
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

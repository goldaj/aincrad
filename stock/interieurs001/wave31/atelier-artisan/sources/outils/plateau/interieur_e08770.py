"""E08770 — Maison-atelier de montage des boîtes de cuir à petite poignée ; invention non canonique, recette métier v31."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v31 import construire_candidat,run
ROW={'origin': 'E08770', 'entrance_id': '108770', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+15_+11', 'plan_x': '1220.070000000', 'plan_z': '3173.250000000', 'game_x': '4054.070068359', 'game_y': '0.158999994', 'game_z': '2955.250000000', 'angle_rad': '-0.138928210', 'sx': '0.874999975', 'sy': '1.078856945', 'sz': '1.081896611', 'threshold_x': '4054.837161636', 'threshold_z': '2960.735939331', 'outward_x': '0.138481732', 'outward_z': '0.990364988', 'shell_width': '14.559999588', 'shell_depth': '11.078621293', 'ground_storey_height': '3.874175290', 'upper_storey_height': '3.355245099', 'storeys': '3', 'door_width': '1.977499944', 'door_height': '2.958225743', 'door_local_x': '0.000000000', 'door_local_z': '5.539310647', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=293
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

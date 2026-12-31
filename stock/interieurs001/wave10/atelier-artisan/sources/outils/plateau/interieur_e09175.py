"""E09175 — Atelier des médaillons de tissu ; invention non canonique, recette métier v10."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v10 import construire_candidat,run
ROW={'origin': 'E09175', 'entrance_id': '109175', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+08_+11', 'plan_x': '-673.940000000', 'plan_z': '3232.800000000', 'game_x': '2160.060058594', 'game_y': '0.080799997', 'game_z': '3014.800048828', 'angle_rad': '0.335103217', 'sx': '1.165000038', 'sy': '1.014404058', 'sz': '1.068965488', 'threshold_x': '2158.260137482', 'threshold_z': '3019.968718262', 'outward_x': '-0.328866647', 'outward_z': '0.944376370', 'shell_width': '19.385600636', 'shell_depth': '10.946206598', 'ground_storey_height': '3.642724974', 'upper_storey_height': '3.154796622', 'storeys': '3', 'door_width': '2.632900086', 'door_height': '2.781495928', 'door_local_x': '0.000000000', 'door_local_z': '5.473103299', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=343
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

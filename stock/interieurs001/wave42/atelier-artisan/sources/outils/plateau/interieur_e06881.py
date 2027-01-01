"""E06881 — Maison-atelier de montage des carnets à élastique décoratif ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E06881', 'entrance_id': '106881', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+12_+10', 'plan_x': '472.290000000', 'plan_z': '2842.170000000', 'game_x': '3306.290039062', 'game_y': '0.569999993', 'game_z': '2624.169921875', 'angle_rad': '-2.429847374', 'sx': '0.787777778', 'sy': '1.007889628', 'sz': '1.184482739', 'threshold_x': '3310.251139221', 'threshold_z': '2619.577703247', 'outward_x': '0.653156331', 'outward_z': '-0.757223090', 'shell_width': '13.108622232', 'shell_depth': '12.129103247', 'ground_storey_height': '4.062803092', 'upper_storey_height': '3.134536744', 'storeys': '2', 'door_width': '1.780377779', 'door_height': '2.763633361', 'door_local_x': '0.000000000', 'door_local_z': '6.064551623', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=223
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

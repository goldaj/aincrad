"""E06145 — Maison-atelier de polissage des poignées de meubles ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E06145', 'entrance_id': '106145', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+05_+09', 'plan_x': '-1298.580000000', 'plan_z': '2719.110000000', 'game_x': '1535.420043945', 'game_y': '0.719999969', 'game_z': '2501.110107422', 'angle_rad': '0.425162206', 'sx': '1.064444471', 'sy': '1.052695036', 'sz': '0.916379331', 'threshold_x': '1533.484798431', 'threshold_z': '2505.384261780', 'outward_x': '-0.412468552', 'outward_z': '0.910971840', 'shell_width': '17.712355996', 'shell_depth': '9.383724351', 'ground_storey_height': '3.780227874', 'upper_storey_height': '3.273881562', 'storeys': '3', 'door_width': '2.405644504', 'door_height': '2.886489789', 'door_local_x': '0.000000000', 'door_local_z': '4.691862176', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=89
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

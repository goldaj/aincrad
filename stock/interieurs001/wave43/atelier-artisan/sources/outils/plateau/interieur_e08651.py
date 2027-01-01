"""E08651 — Maison-atelier de sculpture des petits oiseaux à ailes étendues ; invention non canonique, recette métier v43."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v43 import construire_candidat,run
ROW={'origin': 'E08651', 'entrance_id': '108651', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+11', 'plan_x': '553.490000000', 'plan_z': '3154.460000000', 'game_x': '3387.489990234', 'game_y': '0.179999992', 'game_z': '2936.459960938', 'angle_rad': '0.323933115', 'sx': '0.701666676', 'sy': '1.049923897', 'sz': '0.975862068', 'threshold_x': '3385.899643860', 'threshold_z': '2941.196515503', 'outward_x': '-0.318297570', 'outward_z': '0.947990853', 'shell_width': '11.675733482', 'shell_depth': '9.992827576', 'ground_storey_height': '4.020158601', 'upper_storey_height': '3.265263319', 'storeys': '2', 'door_width': '1.585766687', 'door_height': '2.878891325', 'door_local_x': '0.000000000', 'door_local_z': '4.996413788', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=271
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

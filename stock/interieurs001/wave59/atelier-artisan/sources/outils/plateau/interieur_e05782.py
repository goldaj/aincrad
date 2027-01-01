"""E05782 — Maison-atelier de vases à deux anses en triangle ; invention non canonique, recette métier v59."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v59 import construire_candidat,run
ROW={'origin': 'E05782', 'entrance_id': '105782', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+09', 'plan_x': '-1127.120000000', 'plan_z': '2659.910000000', 'game_x': '1706.880004883', 'game_y': '0.789999962', 'game_z': '2441.909912109', 'angle_rad': '-3.072303085', 'sx': '1.235555587', 'sy': '1.119598985', 'sz': '0.841379298', 'threshold_x': '1707.178256016', 'threshold_z': '2437.612387085', 'outward_x': '0.069234139', 'outward_z': '-0.997600438', 'shell_width': '20.559644963', 'shell_depth': '8.615724015', 'ground_storey_height': '4.183941406', 'upper_storey_height': '3.481952842', 'storeys': '3', 'door_width': '2.792355626', 'door_height': '3.069940416', 'door_local_x': '0.000000000', 'door_local_z': '4.307862007', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=136
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

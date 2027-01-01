"""E06993 — Maison-atelier de présentoirs à lettres en deux gradins ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E06993', 'entrance_id': '106993', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1558.760000000', 'plan_z': '2861.600000000', 'game_x': '1275.239990234', 'game_y': '0.545599997', 'game_z': '2643.600097656', 'angle_rad': '0.293738893', 'sx': '1.249444498', 'sy': '0.997329235', 'sz': '1.257758664', 'threshold_x': '1273.375477600', 'threshold_z': '2649.763995972', 'outward_x': '-0.289532990', 'outward_z': '0.957168035', 'shell_width': '20.790756443', 'shell_depth': '12.879448716', 'ground_storey_height': '3.727019351', 'upper_storey_height': '3.101693921', 'storeys': '3', 'door_width': '2.823744565', 'door_height': '2.734676763', 'door_local_x': '0.000000000', 'door_local_z': '6.439724358', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=152
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

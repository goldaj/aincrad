"""E06702 — Maison-atelier de plats à rebords de deux étages ; invention non canonique, recette métier v55."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v55 import construire_candidat,run
ROW={'origin': 'E06702', 'entrance_id': '106702', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+18_+10', 'plan_x': '1908.750000000', 'plan_z': '2810.710000000', 'game_x': '4742.750000000', 'game_y': '0.610000014', 'game_z': '2592.709960938', 'angle_rad': '-2.839650672', 'sx': '1.168888839', 'sy': '1.067268133', 'sz': '0.916379315', 'threshold_x': '4744.145241852', 'threshold_z': '2588.230354919', 'outward_x': '0.297374894', 'outward_z': '-0.954760793', 'shell_width': '19.450310286', 'shell_depth': '9.383724187', 'ground_storey_height': '4.086569682', 'upper_storey_height': '3.319203894', 'storeys': '2', 'door_width': '2.641688777', 'door_height': '2.926449221', 'door_local_x': '0.000000000', 'door_local_z': '4.691862093', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=97
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

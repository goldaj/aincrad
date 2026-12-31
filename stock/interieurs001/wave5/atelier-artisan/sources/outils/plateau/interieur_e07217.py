"""E07217 — Boîtes à pions compartimentées ; invention non canonique, recette métier v5."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v5 import construire_candidat,run
ROW={'origin': 'E07217', 'entrance_id': '107217', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+07_+10', 'plan_x': '-962.870000000', 'plan_z': '2900.930000000', 'game_x': '1871.130004883', 'game_y': '0.498279989', 'game_z': '2682.929931641', 'angle_rad': '-0.393920784', 'sx': '0.751666679', 'sy': '1.010082006', 'sz': '0.988793126', 'threshold_x': '1873.073098907', 'threshold_z': '2687.604812927', 'outward_x': '0.383811852', 'outward_z': '0.923411318', 'shell_width': '12.507733543', 'shell_depth': '10.125241613', 'ground_storey_height': '4.071640568', 'upper_storey_height': '3.141355040', 'storeys': '2', 'door_width': '1.698766695', 'door_height': '2.769644862', 'door_local_x': '0.000000000', 'door_local_z': '5.062620807', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=171
ROLE_INDEX=30
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E05456 — Maison-atelier de tournage de petits pilastres à deux bagues ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E05456', 'entrance_id': '105456', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+09', 'plan_x': '1635.530000000', 'plan_z': '2606.640000000', 'game_x': '4469.529785156', 'game_y': '0.859999955', 'game_z': '2388.639892578', 'angle_rad': '0.245567820', 'sx': '0.893888916', 'sy': '0.980792940', 'sz': '0.960344817', 'threshold_x': '4468.334435654', 'threshold_z': '2393.409346313', 'outward_x': '-0.243107149', 'outward_z': '0.969999440', 'shell_width': '14.874311557', 'shell_depth': '9.833930927', 'ground_storey_height': '3.755456166', 'upper_storey_height': '3.050266042', 'storeys': '2', 'door_width': '2.020188949', 'door_height': '2.689334241', 'door_local_x': '0.000000000', 'door_local_z': '4.916965463', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=46
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

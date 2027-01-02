"""E06183 — Maison-atelier de poignées octogonales à trois bagues dégradées ; invention non canonique, recette métier v77."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v77 import construire_candidat,run
ROW={'origin': 'E06183', 'entrance_id': '106183', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '658.480000000', 'plan_z': '2725.680000000', 'game_x': '3492.479980469', 'game_y': '0.709999979', 'game_z': '2507.679931641', 'angle_rad': '0.662701550', 'sx': '1.322222189', 'sy': '1.035852075', 'sz': '1.189655179', 'threshold_x': '3488.732478943', 'threshold_z': '2512.481695251', 'outward_x': '-0.615248816', 'outward_z': '0.788332985', 'shell_width': '22.001777231', 'shell_depth': '12.182069030', 'ground_storey_height': '3.719744800', 'upper_storey_height': '3.221499952', 'storeys': '3', 'door_width': '2.988222148', 'door_height': '2.840306389', 'door_local_x': '0.000000000', 'door_local_z': '6.091034515', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=94
ROLE_INDEX=2
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

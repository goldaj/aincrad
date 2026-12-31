"""E05776 — Atelier des plaquettes de porte gravées ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E05776', 'entrance_id': '105776', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+16_+09', 'plan_x': '1280.700000000', 'plan_z': '2658.490000000', 'game_x': '4114.700195312', 'game_y': '0.789999962', 'game_z': '2440.489990234', 'angle_rad': '-0.098611098', 'sx': '1.086666694', 'sy': '1.055112243', 'sz': '1.262068998', 'threshold_x': '4115.336367645', 'threshold_z': '2446.920391235', 'outward_x': '0.098451357', 'outward_z': '0.995141864', 'shell_width': '18.082133788', 'shell_depth': '12.923586541', 'ground_storey_height': '3.788908064', 'upper_storey_height': '3.281399075', 'storeys': '3', 'door_width': '2.455866728', 'door_height': '2.893117769', 'door_local_x': '0.000000000', 'door_local_z': '6.461793270', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=97
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E06929 — Atelier des petits porte-billets à renfort ; invention non canonique, recette métier v20."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v20 import construire_candidat,run
ROW={'origin': 'E06929', 'entrance_id': '106929', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+10', 'plan_x': '365.760000000', 'plan_z': '2849.390000000', 'game_x': '3199.760009766', 'game_y': '0.560000002', 'game_z': '2631.389892578', 'angle_rad': '2.620786376', 'sx': '1.172222202', 'sy': '1.104799628', 'sz': '0.993965519', 'threshold_x': '3197.227775421', 'threshold_z': '2626.975511169', 'outward_x': '-0.497579679', 'outward_z': '-0.867418275', 'shell_width': '19.505777447', 'shell_depth': '10.178206914', 'ground_storey_height': '4.128636211', 'upper_storey_height': '3.435926844', 'storeys': '3', 'door_width': '2.649222177', 'door_height': '3.029360581', 'door_local_x': '0.000000000', 'door_local_z': '5.089103457', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=185
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

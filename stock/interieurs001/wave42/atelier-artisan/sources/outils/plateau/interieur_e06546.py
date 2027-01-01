"""E06546 — Maison-atelier de couture des pochettes à rabat arrondi ; invention non canonique, recette métier v42."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v42 import construire_candidat,run
ROW={'origin': 'E06546', 'entrance_id': '106546', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+13_+10', 'plan_x': '628.180000000', 'plan_z': '2785.500000000', 'game_x': '3462.179931641', 'game_y': '0.629999995', 'game_z': '2567.500000000', 'angle_rad': '-2.446253474', 'sx': '0.784999997', 'sy': '1.110332489', 'sz': '0.831896555', 'threshold_x': '3464.908641357', 'threshold_z': '2564.229546204', 'outward_x': '0.640645910', 'outward_z': '-0.767836452', 'shell_width': '13.062399949', 'shell_depth': '8.518620722', 'ground_storey_height': '3.987203968', 'upper_storey_height': '3.453134041', 'storeys': '3', 'door_width': '1.774099993', 'door_height': '3.044531685', 'door_local_x': '0.000000000', 'door_local_z': '4.259310361', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=146
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

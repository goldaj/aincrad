"""E06547 — Maison-atelier de montage des petits registres à coins mixtes ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E06547', 'entrance_id': '106547', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+19_+10', 'plan_x': '2215.770000000', 'plan_z': '2785.660000000', 'game_x': '5049.770019531', 'game_y': '0.629999995', 'game_z': '2567.659912109', 'angle_rad': '0.238935563', 'sx': '1.216111124', 'sy': '1.043262124', 'sz': '1.037930996', 'threshold_x': '5048.512313766', 'threshold_z': '2572.823144531', 'outward_x': '-0.236668564', 'outward_z': '0.971590444', 'shell_width': '20.236089101', 'shell_depth': '10.628413397', 'ground_storey_height': '3.994650673', 'upper_storey_height': '3.244545206', 'storeys': '2', 'door_width': '2.748411140', 'door_height': '2.860624744', 'door_local_x': '0.000000000', 'door_local_z': '5.314206698', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=180
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

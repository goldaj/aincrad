"""E05339 — Maison-atelier de montage de petits bancs à trois pieds ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E05339', 'entrance_id': '105339', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+09', 'plan_x': '-533.180000000', 'plan_z': '2587.950000000', 'game_x': '2300.820068359', 'game_y': '0.879999995', 'game_z': '2369.949951172', 'angle_rad': '0.604582030', 'sx': '1.343333368', 'sy': '1.021736979', 'sz': '0.856896555', 'threshold_x': '2298.326240997', 'threshold_z': '2373.559565735', 'outward_x': '-0.568418245', 'outward_z': '0.822739751', 'shell_width': '22.353067250', 'shell_depth': '8.774620722', 'ground_storey_height': '3.669057493', 'upper_storey_height': '3.177602006', 'storeys': '3', 'door_width': '3.035933413', 'door_height': '2.801602798', 'door_local_x': '0.000000000', 'door_local_z': '4.387310361', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=4
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

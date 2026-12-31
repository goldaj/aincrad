"""E06123 — Atelier des saucières à pied ovale ; invention non canonique, recette métier v14."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v14 import construire_candidat,run
ROW={'origin': 'E06123', 'entrance_id': '106123', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+09', 'plan_x': '1178.510000000', 'plan_z': '2714.780000000', 'game_x': '4012.510009766', 'game_y': '0.722879946', 'game_z': '2496.780029297', 'angle_rad': '-0.152367245', 'sx': '1.101111096', 'sy': '1.086763024', 'sz': '1.047413795', 'threshold_x': '4013.323960571', 'threshold_z': '2502.080657959', 'outward_x': '0.151778375', 'outward_z': '0.988414551', 'shell_width': '18.322488640', 'shell_depth': '10.725517261', 'ground_storey_height': '4.161215620', 'upper_storey_height': '3.379833006', 'storeys': '2', 'door_width': '2.488511077', 'door_height': '2.979904213', 'door_local_x': '0.000000000', 'door_local_z': '5.362758630', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=89
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E05593 — Maison-atelier de montage des petits plateaux à pieds inclinés ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E05593', 'entrance_id': '105593', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+09', 'plan_x': '1495.680000000', 'plan_z': '2628.270000000', 'game_x': '4329.680175781', 'game_y': '0.829999983', 'game_z': '2410.270019531', 'angle_rad': '3.005107898', 'sx': '0.863333308', 'sy': '0.997944713', 'sz': '0.820689681', 'threshold_x': '4329.108455162', 'threshold_z': '2406.107164612', 'outward_x': '-0.136061408', 'outward_z': '-0.990700405', 'shell_width': '14.365866248', 'shell_depth': '8.403862337', 'ground_storey_height': '3.583619463', 'upper_storey_height': '3.103608056', 'storeys': '3', 'door_width': '1.951133276', 'door_height': '2.736364402', 'door_local_x': '0.000000000', 'door_local_z': '4.201931169', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=108
ROLE_INDEX=4
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

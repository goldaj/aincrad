"""E05595 — Maison-atelier des artisans de petites passoires ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E05595', 'entrance_id': '105595', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+09', 'plan_x': '-1597.960000000', 'plan_z': '2628.290000000', 'game_x': '1236.040039062', 'game_y': '0.829999983', 'game_z': '2410.290039062', 'angle_rad': '-2.469291820', 'sx': '1.368888860', 'sy': '0.926440060', 'sz': '1.168965505', 'threshold_x': '1239.767488403', 'threshold_z': '2405.607349243', 'outward_x': '0.622787785', 'outward_z': '-0.782390807', 'shell_width': '22.778310625', 'shell_depth': '11.970206771', 'ground_storey_height': '3.462106505', 'upper_storey_height': '2.881228587', 'storeys': '3', 'door_width': '3.093688823', 'door_height': '2.540298645', 'door_local_x': '0.000000000', 'door_local_z': '5.985103385', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=99
ROLE_INDEX=3
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

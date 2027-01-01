"""E05063 — Maison-atelier de montage de petits bancs à traverse haute ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E05063', 'entrance_id': '105063', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+07_+09', 'plan_x': '-789.930000000', 'plan_z': '2544.220000000', 'game_x': '2044.069946289', 'game_y': '0.935119987', 'game_z': '2326.219970703', 'angle_rad': '0.385717746', 'sx': '1.277222246', 'sy': '0.950676978', 'sz': '1.232758625', 'threshold_x': '2041.695322571', 'threshold_z': '2332.067963867', 'outward_x': '-0.376224246', 'outward_z': '0.926528638', 'shell_width': '21.252978179', 'shell_depth': '12.623448317', 'ground_storey_height': '3.640142147', 'upper_storey_height': '2.956605400', 'storeys': '2', 'door_width': '2.886522277', 'door_height': '2.606756273', 'door_local_x': '0.000000000', 'door_local_z': '6.311724158', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=19
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

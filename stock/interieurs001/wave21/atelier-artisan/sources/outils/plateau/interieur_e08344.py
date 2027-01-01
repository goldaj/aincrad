"""E08344 — Maison-atelier de montage des petites jardinières ; invention non canonique, recette métier v21."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v21 import construire_candidat,run
ROW={'origin': 'E08344', 'entrance_id': '108344', 'model': 'Cite10', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+08_+11', 'plan_x': '-641.730000000', 'plan_z': '3104.510000000', 'game_x': '2192.270019531', 'game_y': '0.243959993', 'game_z': '2886.510009766', 'angle_rad': '0.414690218', 'sx': '1.223888931', 'sy': '0.987809002', 'sz': '1.187068960', 'threshold_x': '2189.821237640', 'threshold_z': '2892.072656250', 'outward_x': '-0.402906424', 'outward_z': '0.915241178', 'shell_width': '20.365511810', 'shell_depth': '12.155586149', 'ground_storey_height': '3.981858089', 'upper_storey_height': '3.072085997', 'storeys': '2', 'door_width': '2.765988984', 'door_height': '2.708572285', 'door_local_x': '0.000000000', 'door_local_z': '6.077793075', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=189
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

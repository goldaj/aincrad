"""E09799 — Maison-atelier de montage de boîtes à accessoires avec poignée ; invention non canonique, recette métier v26."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v26 import construire_candidat,run
ROW={'origin': 'E09799', 'entrance_id': '109799', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+02_+12', 'plan_x': '-2295.810000000', 'plan_z': '3322.670000000', 'game_x': '538.190002441', 'game_y': '-0.028679999', 'game_z': '3104.669921875', 'angle_rad': '-2.746101051', 'sx': '0.918888907', 'sy': '1.006686687', 'sz': '1.207758590', 'threshold_x': '540.572355652', 'threshold_z': '3098.963536377', 'outward_x': '0.385261890', 'outward_z': '-0.922807280', 'shell_width': '15.290311407', 'shell_depth': '12.367447962', 'ground_storey_height': '3.854603326', 'upper_storey_height': '3.130795598', 'storeys': '2', 'door_width': '2.076688929', 'door_height': '2.760334897', 'door_local_x': '0.000000000', 'door_local_z': '6.183723981', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=299
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

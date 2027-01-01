"""E09223 — Maison-atelier de montage des petites boîtes à tricot et deux pelotes ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E09223', 'entrance_id': '109223', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+19_+11', 'plan_x': '2150.850000000', 'plan_z': '3239.470000000', 'game_x': '4984.850097656', 'game_y': '0.070000000', 'game_z': '3021.469970703', 'angle_rad': '-0.407708935', 'sx': '0.762222198', 'sy': '1.068598986', 'sz': '1.256034456', 'threshold_x': '4987.399993744', 'threshold_z': '3027.373737183', 'outward_x': '0.396507101', 'outward_z': '0.918031655', 'shell_width': '12.683377368', 'shell_depth': '12.861792830', 'ground_storey_height': '4.091665516', 'upper_storey_height': '3.323342845', 'storeys': '2', 'door_width': '1.722622167', 'door_height': '2.930098419', 'door_local_x': '0.000000000', 'door_local_z': '6.430896415', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=294
ROLE_INDEX=26
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

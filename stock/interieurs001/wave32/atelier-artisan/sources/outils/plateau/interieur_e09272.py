"""E09272 — Maison-atelier de montage de boîtes à accessoires à deux compartiments ; invention non canonique, recette métier v32."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v32 import construire_candidat,run
ROW={'origin': 'E09272', 'entrance_id': '109272', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+06_+11', 'plan_x': '-1260.430000000', 'plan_z': '3247.140000000', 'game_x': '1573.569946289', 'game_y': '0.059999999', 'game_z': '3029.139892578', 'angle_rad': '-2.606300155', 'sx': '1.332777789', 'sy': '1.026563168', 'sz': '1.092241376', 'threshold_x': '1576.422525024', 'threshold_z': '3024.329867249', 'outward_x': '0.510092645', 'outward_z': '-0.860119465', 'shell_width': '22.177422414', 'shell_depth': '11.184551688', 'ground_storey_height': '3.686388335', 'upper_storey_height': '3.192611451', 'storeys': '3', 'door_width': '3.012077804', 'door_height': '2.814836205', 'door_local_x': '0.000000000', 'door_local_z': '5.592275844', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=354
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

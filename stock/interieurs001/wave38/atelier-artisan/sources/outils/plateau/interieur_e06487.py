"""E06487 — Maison-atelier de couture des petits coussins à pan central ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E06487', 'entrance_id': '106487', 'model': 'Cite2', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '2', 'tile': '+20_+09', 'plan_x': '2350.450000000', 'plan_z': '2775.510000000', 'game_x': '5184.450195312', 'game_y': '0.649959981', 'game_z': '2557.510009766', 'angle_rad': '0.201934598', 'sx': '1.058333310', 'sy': '1.038027525', 'sz': '1.121551756', 'threshold_x': '5183.298481979', 'threshold_z': '2563.135672607', 'outward_x': '-0.200564993', 'outward_z': '0.979680399', 'shell_width': '17.610666270', 'shell_depth': '11.484689985', 'ground_storey_height': '4.184288953', 'upper_storey_height': '3.228265603', 'storeys': '2', 'door_width': '2.391833279', 'door_height': '2.846271473', 'door_local_x': '0.000000000', 'door_local_z': '5.742344992', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=184
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

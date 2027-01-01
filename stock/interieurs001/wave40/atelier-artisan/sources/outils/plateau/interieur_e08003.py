"""E08003 — Maison-atelier de préparation des petits gâteaux aux trois baies ; invention non canonique, recette métier v40."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v40 import construire_candidat,run
ROW={'origin': 'E08003', 'entrance_id': '108003', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+20_+11', 'plan_x': '2379.630000000', 'plan_z': '3043.990000000', 'game_x': '5213.629882812', 'game_y': '0.316040009', 'game_z': '2825.989990234', 'angle_rad': '0.649437010', 'sx': '0.830555563', 'sy': '1.092833161', 'sz': '1.000862099', 'threshold_x': '5210.530954285', 'threshold_z': '2830.071198425', 'outward_x': '-0.604738123', 'outward_z': '0.796424386', 'shell_width': '13.820444576', 'shell_depth': '10.248827898', 'ground_storey_height': '4.184458175', 'upper_storey_height': '3.398711132', 'storeys': '2', 'door_width': '1.877055573', 'door_height': '2.996548528', 'door_local_x': '0.000000000', 'door_local_z': '5.124413949', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=258
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

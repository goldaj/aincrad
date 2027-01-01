"""E05188 — Maison-atelier de montage de petits bancs à deux accoudoirs inclinés ; invention non canonique, recette métier v39."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v39 import construire_candidat,run
ROW={'origin': 'E05188', 'entrance_id': '105188', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+13_+09', 'plan_x': '586.150000000', 'plan_z': '2563.740000000', 'game_x': '3420.149902344', 'game_y': '0.917039931', 'game_z': '2345.739990234', 'angle_rad': '0.735656267', 'sx': '0.886111084', 'sy': '1.019305587', 'sz': '0.865517233', 'threshold_x': '3417.176073303', 'threshold_z': '2349.025423889', 'outward_x': '-0.671073850', 'outward_z': '0.741390509', 'shell_width': '14.744888440', 'shell_depth': '8.862896471', 'ground_storey_height': '3.902921092', 'upper_storey_height': '3.170040375', 'storeys': '2', 'door_width': '2.002611050', 'door_height': '2.794935919', 'door_local_x': '0.000000000', 'door_local_z': '4.431448235', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=47
ROLE_INDEX=0
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

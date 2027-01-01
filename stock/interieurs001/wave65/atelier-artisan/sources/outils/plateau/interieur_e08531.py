"""E08531 — Maison-atelier de petits étuis à bride et deux passants ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E08531', 'entrance_id': '108531', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+00_+11', 'plan_x': '-2601.750000000', 'plan_z': '3135.990000000', 'game_x': '232.250000000', 'game_y': '0.199999988', 'game_z': '2917.989990234', 'angle_rad': '2.501754941', 'sx': '1.215555563', 'sy': '1.049913883', 'sz': '0.895689657', 'threshold_x': '229.511900024', 'threshold_z': '2914.311189880', 'outward_x': '-0.597065264', 'outward_z': '-0.802192664', 'shell_width': '20.226844574', 'shell_depth': '9.171862084', 'ground_storey_height': '3.770240755', 'upper_storey_height': '3.265232177', 'storeys': '3', 'door_width': '2.747155573', 'door_height': '2.878863868', 'door_local_x': '0.000000000', 'door_local_z': '4.585931042', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=323
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

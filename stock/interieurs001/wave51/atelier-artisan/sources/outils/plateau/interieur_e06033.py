"""E06033 — Maison-atelier de cruches à lèvre triangulaire et anse ronde ; invention non canonique, recette métier v51."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v51 import construire_candidat,run
ROW={'origin': 'E06033', 'entrance_id': '106033', 'model': 'Cite0', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+16_+09', 'plan_x': '1397.330000000', 'plan_z': '2700.260000000', 'game_x': '4231.330078125', 'game_y': '0.740000010', 'game_z': '2482.260009766', 'angle_rad': '3.011565628', 'sx': '0.866111128', 'sy': '1.084408998', 'sz': '0.963793091', 'threshold_x': '4230.690250549', 'threshold_z': '2477.367045288', 'outward_x': '-0.129660940', 'outward_z': '-0.991558390', 'shell_width': '14.412089171', 'shell_depth': '9.869241248', 'ground_storey_height': '4.152202055', 'upper_storey_height': '3.372511985', 'storeys': '2', 'door_width': '1.957411149', 'door_height': '2.973449474', 'door_local_x': '0.000000000', 'door_local_z': '4.934620624', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=96
ROLE_INDEX=7
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

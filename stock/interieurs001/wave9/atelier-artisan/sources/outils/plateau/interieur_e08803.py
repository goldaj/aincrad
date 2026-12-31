"""E08803 — Atelier des ceintures à pièces cousues ; invention non canonique, recette métier v9."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v9 import construire_candidat,run
ROW={'origin': 'E08803', 'entrance_id': '108803', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+06_+11', 'plan_x': '-1046.670000000', 'plan_z': '3177.420000000', 'game_x': '1787.329956055', 'game_y': '0.149999991', 'game_z': '2959.419921875', 'angle_rad': '-2.658310956', 'sx': '0.918888869', 'sy': '1.107602000', 'sz': '1.172413801', 'threshold_x': '1790.119363098', 'threshold_z': '2954.104630737', 'outward_x': '0.464687533', 'outward_z': '-0.885474730', 'shell_width': '15.290310781', 'shell_depth': '12.005517320', 'ground_storey_height': '3.977398783', 'upper_storey_height': '3.444642221', 'storeys': '3', 'door_width': '2.076688844', 'door_height': '3.037044685', 'door_local_x': '0.000000000', 'door_local_z': '6.002758660', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=304
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

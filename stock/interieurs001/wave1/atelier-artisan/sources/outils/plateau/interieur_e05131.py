"""E05131 — Orfèvrerie des astres ; invention non canonique, recette métier v1."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v1 import construire_candidat,run
ROW={'origin': 'E05131', 'entrance_id': '105131', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+04_+09', 'plan_x': '-1612.120000000', 'plan_z': '2555.180000000', 'game_x': '1221.880004883', 'game_y': '0.921279967', 'game_z': '2337.179931641', 'angle_rad': '0.433539793', 'sx': '1.124444407', 'sy': '1.003064513', 'sz': '1.219827538', 'threshold_x': '1219.256352234', 'threshold_z': '2342.847640991', 'outward_x': '-0.420085734', 'outward_z': '0.907484422', 'shell_width': '18.710754941', 'shell_depth': '12.491033985', 'ground_storey_height': '3.840734021', 'upper_storey_height': '3.119530636', 'storeys': '2', 'door_width': '2.541244361', 'door_height': '2.750402895', 'door_local_x': '0.000000000', 'door_local_z': '6.245516993', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=87
ROLE_INDEX=17
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

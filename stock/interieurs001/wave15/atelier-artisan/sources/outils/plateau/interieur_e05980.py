"""E05980 — Atelier des poignées courbes de coffret ; invention non canonique, recette métier v15."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v15 import construire_candidat,run
ROW={'origin': 'E05980', 'entrance_id': '105980', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+12_+09', 'plan_x': '488.390000000', 'plan_z': '2692.010000000', 'game_x': '3322.389892578', 'game_y': '0.753960013', 'game_z': '2474.010009766', 'angle_rad': '0.736354407', 'sx': '1.432222268', 'sy': '0.967959881', 'sz': '1.112931061', 'threshold_x': '3318.563026428', 'threshold_z': '2478.231935730', 'outward_x': '-0.671591281', 'outward_z': '0.740921825', 'shell_width': '23.832178540', 'shell_depth': '11.396414064', 'ground_storey_height': '3.617266075', 'upper_storey_height': '3.010355229', 'storeys': '3', 'door_width': '3.236822326', 'door_height': '2.654145993', 'door_local_x': '0.000000000', 'door_local_z': '5.698207032', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=118
ROLE_INDEX=5
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

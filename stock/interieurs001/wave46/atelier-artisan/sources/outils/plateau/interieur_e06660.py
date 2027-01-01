"""E06660 — Maison-atelier de montage des cadres de broderie à pied croisé ; invention non canonique, recette métier v46."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v46 import construire_candidat,run
ROW={'origin': 'E06660', 'entrance_id': '106660', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+10', 'plan_x': '-866.040000000', 'plan_z': '2803.970000000', 'game_x': '1967.959960938', 'game_y': '0.616119981', 'game_z': '2585.969970703', 'angle_rad': '0.352207444', 'sx': '0.713888904', 'sy': '0.945363641', 'sz': '0.967241384', 'threshold_x': '1966.251571503', 'threshold_z': '2590.618243713', 'outward_x': '-0.344970583', 'outward_z': '0.938613497', 'shell_width': '11.879111362', 'shell_depth': '9.904551770', 'ground_storey_height': '3.619797381', 'upper_storey_height': '2.940080923', 'storeys': '2', 'door_width': '1.613388923', 'door_height': '2.592187103', 'door_local_x': '0.000000000', 'door_local_z': '4.952275885', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=174
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

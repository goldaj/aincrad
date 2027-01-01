"""E06519 — Maison-atelier de plats à collerette à quatre pastilles ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E06519', 'entrance_id': '106519', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+18_+10', 'plan_x': '1883.130000000', 'plan_z': '2781.070000000', 'game_x': '4717.129882812', 'game_y': '0.639999986', 'game_z': '2563.070068359', 'angle_rad': '-2.830574973', 'sx': '1.028888895', 'sy': '1.039175391', 'sz': '1.078448283', 'threshold_x': '4718.819661865', 'threshold_z': '2557.813327637', 'outward_x': '0.306027649', 'outward_z': '-0.952022625', 'shell_width': '17.120711217', 'shell_depth': '11.043310423', 'ground_storey_height': '3.731678830', 'upper_storey_height': '3.231835467', 'storeys': '3', 'door_width': '2.325288903', 'door_height': '2.849418923', 'door_local_x': '0.000000000', 'door_local_z': '5.521655211', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=108
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E06620 — Maison-atelier de décoration des petits pots à collerette supérieure ; invention non canonique, recette métier v36."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v36 import construire_candidat,run
ROW={'origin': 'E06620', 'entrance_id': '106620', 'model': 'Cite6', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+07_+10', 'plan_x': '-880.430000000', 'plan_z': '2797.370000000', 'game_x': '1953.569946289', 'game_y': '0.620000005', 'game_z': '2579.370117188', 'angle_rad': '-2.704213158', 'sx': '0.741666658', 'sy': '1.037645817', 'sz': '1.154310370', 'threshold_x': '1956.073257141', 'threshold_z': '2574.016394043', 'outward_x': '0.423567099', 'outward_z': '-0.905864732', 'shell_width': '12.341333185', 'shell_depth': '11.820138194', 'ground_storey_height': '4.182750288', 'upper_storey_height': '3.227078490', 'storeys': '2', 'door_width': '1.676166646', 'door_height': '2.845224830', 'door_local_x': '0.000000000', 'door_local_z': '5.910069097', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=112
ROLE_INDEX=8
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

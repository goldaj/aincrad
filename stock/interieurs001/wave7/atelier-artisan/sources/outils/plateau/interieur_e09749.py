"""E09749 — Casiers à flotteurs ; invention non canonique, recette métier v7."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v7 import construire_candidat,run
ROW={'origin': 'E09749', 'entrance_id': '109749', 'model': 'Cite4', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+12', 'plan_x': '1666.150000000', 'plan_z': '3315.270000000', 'game_x': '4500.149902344', 'game_y': '-0.019079998', 'game_z': '3097.270019531', 'angle_rad': '0.408756113', 'sx': '0.771666679', 'sy': '0.944703937', 'sz': '1.146551698', 'threshold_x': '4497.816626740', 'threshold_z': '3102.656741333', 'outward_x': '-0.397468225', 'outward_z': '0.917615938', 'shell_width': '12.840533530', 'shell_depth': '11.740689386', 'ground_storey_height': '3.617271373', 'upper_storey_height': '2.938029243', 'storeys': '2', 'door_width': '1.743966693', 'door_height': '2.590378194', 'door_local_x': '0.000000000', 'door_local_z': '5.870344693', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=357
ROLE_INDEX=32
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

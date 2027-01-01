"""E07144 — Maison-atelier de montage des petits arceaux pour plantes grimpantes ; invention non canonique, recette métier v28."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v28 import construire_candidat,run
ROW={'origin': 'E07144', 'entrance_id': '107144', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+10', 'plan_x': '1709.470000000', 'plan_z': '2888.460000000', 'game_x': '4543.470214844', 'game_y': '0.509999990', 'game_z': '2670.459960938', 'angle_rad': '0.293913454', 'sx': '0.715555545', 'sy': '1.112931967', 'sz': '1.041379310', 'threshold_x': '4541.925574036', 'threshold_z': '2675.563179321', 'outward_x': '-0.289700069', 'outward_z': '0.957117480', 'shell_width': '11.906844269', 'shell_depth': '10.663724133', 'ground_storey_height': '3.996538693', 'upper_storey_height': '3.461218417', 'storeys': '3', 'door_width': '1.617155532', 'door_height': '3.051659453', 'door_local_x': '0.000000000', 'door_local_z': '5.331862067', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=228
ROLE_INDEX=15
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

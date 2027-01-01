"""E07855 — Maison-atelier de pots à fleur à deux feuilles en V ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E07855', 'entrance_id': '107855', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+04_+10', 'plan_x': '-1633.420000000', 'plan_z': '3015.480000000', 'game_x': '1200.579956055', 'game_y': '0.350079983', 'game_z': '2797.479980469', 'angle_rad': '-2.505245616', 'sx': '1.049999988', 'sy': '1.140729308', 'sz': '1.051724156', 'threshold_x': '1203.779951477', 'threshold_z': '2793.149114685', 'outward_x': '0.594261437', 'outward_z': '-0.804271934', 'shell_width': '17.471999802', 'shell_depth': '10.769655359', 'ground_storey_height': '4.096358945', 'upper_storey_height': '3.547668148', 'storeys': '3', 'door_width': '2.372999973', 'door_height': '3.127879763', 'door_local_x': '0.000000000', 'door_local_z': '5.384827680', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=271
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

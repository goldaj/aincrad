"""E07599 — Maison-atelier de pains à motif de croix oblongue ; invention non canonique, recette métier v54."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v54 import construire_candidat,run
ROW={'origin': 'E07599', 'entrance_id': '107599', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+19_+10', 'plan_x': '2071.840000000', 'plan_z': '2966.690000000', 'game_x': '4905.839843750', 'game_y': '0.409999996', 'game_z': '2748.689941406', 'angle_rad': '-2.861816395', 'sx': '1.063333363', 'sy': '1.094623804', 'sz': '0.983620677', 'threshold_x': '4907.230526123', 'threshold_z': '2743.849622498', 'outward_x': '0.276140613', 'outward_z': '-0.961117247', 'shell_width': '17.693867164', 'shell_depth': '10.072275731', 'ground_storey_height': '4.090609156', 'upper_storey_height': '3.404280031', 'storeys': '3', 'door_width': '2.403133401', 'door_height': '3.001458471', 'door_local_x': '0.000000000', 'door_local_z': '5.036137866', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=18
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

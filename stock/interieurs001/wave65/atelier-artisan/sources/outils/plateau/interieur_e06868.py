"""E06868 — Maison-atelier de cahiers à double dos et bande diagonale ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E06868', 'entrance_id': '106868', 'model': 'Cite5', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+15_+10', 'plan_x': '1179.200000000', 'plan_z': '2839.110000000', 'game_x': '4013.199951172', 'game_y': '0.569999993', 'game_z': '2621.110107422', 'angle_rad': '3.040363554', 'sx': '0.923333332', 'sy': '1.107395530', 'sz': '1.126724092', 'threshold_x': '4012.616974831', 'threshold_z': '2615.370812378', 'outward_x': '-0.101056300', 'outward_z': '-0.994880709', 'shell_width': '15.364266646', 'shell_depth': '11.537654704', 'ground_storey_height': '4.138337095', 'upper_storey_height': '3.444000098', 'storeys': '3', 'door_width': '2.086733331', 'door_height': '3.036478543', 'door_local_x': '0.000000000', 'door_local_z': '5.768827352', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=210
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

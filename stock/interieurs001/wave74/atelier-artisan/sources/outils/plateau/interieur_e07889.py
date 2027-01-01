"""E07889 — Maison-atelier de pots à trois tiges en arc et feuilles ; invention non canonique, recette métier v74."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v74 import construire_candidat,run
ROW={'origin': 'E07889', 'entrance_id': '107889', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+01_+10', 'plan_x': '-2326.470000000', 'plan_z': '3022.390000000', 'game_x': '507.529998779', 'game_y': '0.342440009', 'game_z': '2804.389892578', 'angle_rad': '3.089756374', 'sx': '0.776111112', 'sy': '1.091059685', 'sz': '1.012931022', 'threshold_x': '507.261285496', 'threshold_z': '2799.210651855', 'outward_x': '-0.051813069', 'outward_z': '-0.998656801', 'shell_width': '12.914488912', 'shell_depth': '10.372413662', 'ground_storey_height': '3.917995328', 'upper_storey_height': '3.393195620', 'storeys': '3', 'door_width': '1.754011114', 'door_height': '2.991685656', 'door_local_x': '0.000000000', 'door_local_z': '5.186206831', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=208
ROLE_INDEX=16
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E06729 — Petits porte-savons de bois ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v4 import construire_candidat,run
ROW={'origin': 'E06729', 'entrance_id': '106729', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+17_+10', 'plan_x': '1531.930000000', 'plan_z': '2814.790000000', 'game_x': '4365.930175781', 'game_y': '0.602840006', 'game_z': '2596.790039062', 'angle_rad': '2.818008594', 'sx': '0.924999996', 'sy': '1.036251426', 'sz': '1.237068947', 'threshold_x': '4363.916240845', 'threshold_z': '2590.784957886', 'outward_x': '-0.317966649', 'outward_z': '-0.948101898', 'shell_width': '15.391999932', 'shell_depth': '12.667586016', 'ground_storey_height': '3.872471578', 'upper_storey_height': '3.222741934', 'storeys': '3', 'door_width': '2.090499991', 'door_height': '2.841401409', 'door_local_x': '0.000000000', 'door_local_z': '6.333793008', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=146
ROLE_INDEX=23
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

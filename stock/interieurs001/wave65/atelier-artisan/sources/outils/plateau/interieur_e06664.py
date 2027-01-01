"""E06664 — Maison-atelier de bourses à poignée à couture double ; invention non canonique, recette métier v65."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v65 import construire_candidat,run
ROW={'origin': 'E06664', 'entrance_id': '106664', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+05_+10', 'plan_x': '-1400.360000000', 'plan_z': '2804.680000000', 'game_x': '1433.640014648', 'game_y': '0.613279998', 'game_z': '2586.679931641', 'angle_rad': '0.368788062', 'sx': '1.422777789', 'sy': '1.133894682', 'sz': '1.156034539', 'threshold_x': '1431.506339722', 'threshold_z': '2592.200870972', 'outward_x': '-0.360485244', 'outward_z': '0.932764916', 'shell_width': '23.675022403', 'shell_depth': '11.837793678', 'ground_storey_height': '4.071815803', 'upper_storey_height': '3.526412461', 'storeys': '3', 'door_width': '3.215477802', 'door_height': '3.109139218', 'door_local_x': '0.000000000', 'door_local_z': '5.918896839', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=167
ROLE_INDEX=9
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E07663 — Maison-atelier de paquets à double corde et deux petits cachets ; invention non canonique, recette métier v72."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v72 import construire_candidat,run
ROW={'origin': 'E07663', 'entrance_id': '107663', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+04_+10', 'plan_x': '-1599.740000000', 'plan_z': '2977.850000000', 'game_x': '1234.260009766', 'game_y': '0.399999976', 'game_z': '2759.850097656', 'angle_rad': '-2.519208247', 'sx': '1.276666697', 'sy': '1.028170466', 'sz': '0.875862070', 'threshold_x': '1236.874306946', 'threshold_z': '2756.206553040', 'outward_x': '0.582974124', 'outward_z': '-0.812490721', 'shell_width': '21.243733834', 'shell_depth': '8.968827598', 'ground_storey_height': '3.692160145', 'upper_storey_height': '3.197610151', 'storeys': '3', 'door_width': '2.885266735', 'door_height': '2.819243419', 'door_local_x': '0.000000000', 'door_local_z': '4.484413799', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=143
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

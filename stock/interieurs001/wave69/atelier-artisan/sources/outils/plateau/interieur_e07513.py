"""E07513 — Maison-atelier de paquets à corde en T et cachet rond ; invention non canonique, recette métier v69."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v69 import construire_candidat,run
ROW={'origin': 'E07513', 'entrance_id': '107513', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '3', 'tile': '+01_+10', 'plan_x': '-2322.180000000', 'plan_z': '2951.610000000', 'game_x': '511.820007324', 'game_y': '0.429999977', 'game_z': '2733.610107422', 'angle_rad': '3.126233756', 'sx': '1.298333355', 'sy': '0.957698882', 'sz': '1.171551720', 'threshold_x': '511.727882986', 'threshold_z': '2727.612470093', 'outward_x': '-0.015358293', 'outward_z': '-0.999882054', 'shell_width': '21.604267030', 'shell_depth': '11.996689614', 'ground_storey_height': '3.439096684', 'upper_storey_height': '2.978443522', 'storeys': '3', 'door_width': '2.934233383', 'door_height': '2.626010333', 'door_local_x': '0.000000000', 'door_local_z': '5.998344807', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=187
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

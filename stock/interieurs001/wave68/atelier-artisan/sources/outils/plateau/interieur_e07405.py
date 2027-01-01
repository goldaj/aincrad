"""E07405 — Maison-atelier de paquets à double corde et cachet rond ; invention non canonique, recette métier v68."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v68 import construire_candidat,run
ROW={'origin': 'E07405', 'entrance_id': '107405', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+14_+10', 'plan_x': '862.240000000', 'plan_z': '2933.130000000', 'game_x': '3696.239990234', 'game_y': '0.459479988', 'game_z': '2715.129882812', 'angle_rad': '2.934422065', 'sx': '1.266111118', 'sy': '1.056445122', 'sz': '1.262068958', 'threshold_x': '3694.910852356', 'threshold_z': '2708.806263428', 'outward_x': '-0.205691817', 'outward_z': '-0.978616818', 'shell_width': '21.068088996', 'shell_depth': '12.923586131', 'ground_storey_height': '3.793694432', 'upper_storey_height': '3.285544329', 'storeys': '3', 'door_width': '2.861411126', 'door_height': '2.896772524', 'door_local_x': '0.000000000', 'door_local_z': '6.461793066', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=176
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

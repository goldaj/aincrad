"""E07819 — Boucles et petits fermoirs ; invention non canonique, recette métier v2."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v2 import construire_candidat,run
ROW={'origin': 'E07819', 'entrance_id': '107819', 'model': 'Rue6', 'bank': 'ville', 'role_hint': 'Cuivre', 'roof': 'ardoise', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+10', 'plan_x': '2301.360000000', 'plan_z': '3008.050000000', 'game_x': '5135.359863281', 'game_y': '0.359999985', 'game_z': '2790.050048828', 'angle_rad': '-2.931629544', 'sx': '0.792222210', 'sy': '0.970651865', 'sz': '1.151724100', 'threshold_x': '5136.588902588', 'threshold_z': '2784.282723999', 'outward_x': '0.208423820', 'outward_z': '-0.978038604', 'shell_width': '13.182577567', 'shell_depth': '11.793654786', 'ground_storey_height': '3.633149931', 'upper_storey_height': '3.018727300', 'storeys': '3', 'door_width': '1.708823306', 'door_height': '2.590669828', 'door_local_x': '0.000000000', 'door_local_z': '5.896827393', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=246
ROLE_INDEX=20
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

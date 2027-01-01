"""E08129 — Maison-atelier de gâteaux à deux rangées de noix ; invention non canonique, recette métier v58."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v58 import construire_candidat,run
ROW={'origin': 'E08129', 'entrance_id': '108129', 'model': 'Cite1', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+14_+11', 'plan_x': '908.870000000', 'plan_z': '3066.520000000', 'game_x': '3742.870117188', 'game_y': '0.289999992', 'game_z': '2848.520019531', 'angle_rad': '3.020466797', 'sx': '1.276666610', 'sy': '1.035831094', 'sz': '1.137931089', 'threshold_x': '3742.166137314', 'threshold_z': '2842.736499634', 'outward_x': '-0.120829891', 'outward_z': '-0.992673228', 'shell_width': '21.243732398', 'shell_depth': '11.652414354', 'ground_storey_height': '3.870900797', 'upper_storey_height': '3.221434702', 'storeys': '3', 'door_width': '2.885266540', 'door_height': '2.840248859', 'door_local_x': '0.000000000', 'door_local_z': '5.826207177', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=287
ROLE_INDEX=19
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E08559 — Atelier des petits protège-poignets en cuir souple ; invention non canonique, recette métier v18."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v18 import construire_candidat,run
ROW={'origin': 'E08559', 'entrance_id': '108559', 'model': 'Cite7', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+20_+11', 'plan_x': '2522.370000000', 'plan_z': '3140.230000000', 'game_x': '5356.370117188', 'game_y': '0.199999988', 'game_z': '2922.229980469', 'angle_rad': '0.658512735', 'sx': '1.087222195', 'sy': '1.082399845', 'sz': '1.115517229', 'threshold_x': '5352.875046387', 'threshold_z': '2926.747183228', 'outward_x': '-0.611941246', 'outward_z': '0.790903225', 'shell_width': '18.091377326', 'shell_depth': '11.422896422', 'ground_storey_height': '3.886897844', 'upper_storey_height': '3.366263518', 'storeys': '3', 'door_width': '2.457122161', 'door_height': '2.967940375', 'door_local_x': '0.000000000', 'door_local_z': '5.711448211', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=254
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

"""E07269 — Maison-atelier de préparation des plis à tampon de cire allongée ; invention non canonique, recette métier v38."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v38 import construire_candidat,run
ROW={'origin': 'E07269', 'entrance_id': '107269', 'model': 'Cite11', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+10', 'plan_x': '333.930000000', 'plan_z': '2911.100000000', 'game_x': '3167.929931641', 'game_y': '0.479999989', 'game_z': '2693.100097656', 'angle_rad': '-0.438950317', 'sx': '1.056666674', 'sy': '1.058794498', 'sz': '1.170689625', 'threshold_x': '3170.477289581', 'threshold_z': '2698.525793457', 'outward_x': '0.424989528', 'outward_z': '0.905198266', 'shell_width': '17.582933459', 'shell_depth': '11.987861761', 'ground_storey_height': '3.802131044', 'upper_storey_height': '3.292850890', 'storeys': '3', 'door_width': '2.388066684', 'door_height': '2.903214515', 'door_local_x': '0.000000000', 'door_local_z': '5.993930881', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=234
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

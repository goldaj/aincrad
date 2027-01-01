"""E07169 — Maison-atelier de paquets à lien oblique et cire ronde ; invention non canonique, recette métier v60."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v60 import construire_candidat,run
ROW={'origin': 'E07169', 'entrance_id': '107169', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '4', 'tile': '+12_+10', 'plan_x': '455.610000000', 'plan_z': '2892.840000000', 'game_x': '3289.610107422', 'game_y': '0.509999990', 'game_z': '2674.840087891', 'angle_rad': '0.703367693', 'sx': '0.737222221', 'sy': '1.003008842', 'sz': '0.983620725', 'threshold_x': '3286.352784729', 'threshold_z': '2678.680990906', 'outward_x': '-0.646789783', 'outward_z': '0.762668327', 'shell_width': '12.267377763', 'shell_depth': '10.072276227', 'ground_storey_height': '3.748244044', 'upper_storey_height': '3.119357500', 'storeys': '3', 'door_width': '1.666122220', 'door_height': '2.750250246', 'door_local_x': '0.000000000', 'door_local_z': '5.036138113', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=231
ROLE_INDEX=13
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

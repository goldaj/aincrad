"""E06830 — Maison-atelier de reliure des reçus de commerce ; invention non canonique, recette métier v22."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v22 import construire_candidat,run
ROW={'origin': 'E06830', 'entrance_id': '106830', 'model': 'Cite8', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+01_+10', 'plan_x': '-2376.110000000', 'plan_z': '2831.380000000', 'game_x': '457.890014648', 'game_y': '0.579999983', 'game_z': '2613.379882812', 'angle_rad': '-2.811201824', 'sx': '1.003888903', 'sy': '1.062769890', 'sz': '0.918965506', 'threshold_x': '459.416410217', 'threshold_z': '2608.929252014', 'outward_x': '0.324412745', 'outward_z': '-0.945915626', 'shell_width': '16.704711346', 'shell_depth': '9.410206785', 'ground_storey_height': '4.069345908', 'upper_storey_height': '3.305214357', 'storeys': '2', 'door_width': '2.268788921', 'door_height': '2.914115038', 'door_local_x': '0.000000000', 'door_local_z': '4.705103393', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=172
ROLE_INDEX=12
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

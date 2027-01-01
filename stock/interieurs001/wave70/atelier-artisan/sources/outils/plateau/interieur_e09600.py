"""E09600 — Maison-atelier de porte-linges à deux montants et barre croisée ; invention non canonique, recette métier v70."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v70 import construire_candidat,run
ROW={'origin': 'E09600', 'entrance_id': '109600', 'model': 'Cite3', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_terrasse', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+00_+12', 'plan_x': '-2612.610000000', 'plan_z': '3293.070000000', 'game_x': '221.389999390', 'game_y': '0.009720000', 'game_z': '3075.070068359', 'angle_rad': '-2.582563671', 'sx': '1.416111083', 'sy': '1.098134518', 'sz': '1.225000034', 'threshold_x': '224.716437683', 'threshold_z': '3069.752851562', 'outward_x': '0.530363248', 'outward_z': '-0.847770503', 'shell_width': '23.564088424', 'shell_depth': '12.544000348', 'ground_storey_height': '3.943401053', 'upper_storey_height': '3.415198350', 'storeys': '3', 'door_width': '3.200411048', 'door_height': '3.011084847', 'door_local_x': '0.000000000', 'door_local_z': '6.272000174', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=391
ROLE_INDEX=27
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

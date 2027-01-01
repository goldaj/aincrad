"""E08991 — Maison-atelier de petits étuis à bride croisée et rivet ; invention non canonique, recette métier v61."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
from artisan_v61 import construire_candidat,run
ROW={'origin': 'E08991', 'entrance_id': '108991', 'model': 'Cite9', 'bank': 'ville', 'role_hint': 'habitation_polyvalente', 'roof': 'toit_pente', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '1', 'tile': '+17_+11', 'plan_x': '1693.720000000', 'plan_z': '3206.100000000', 'game_x': '4527.720214844', 'game_y': '0.109999999', 'game_z': '2988.100097656', 'angle_rad': '0.418006354', 'sx': '1.252222225', 'sy': '1.094653606', 'sz': '1.005172427', 'threshold_x': '4525.631055450', 'threshold_z': '2992.803468628', 'outward_x': '-0.405939267', 'outward_z': '0.913900055', 'shell_width': '20.836977830', 'shell_depth': '10.292965650', 'ground_storey_height': '4.090720527', 'upper_storey_height': '3.404372716', 'storeys': '3', 'door_width': '2.830022229', 'door_height': '3.001540189', 'door_local_x': '0.000000000', 'door_local_z': '5.146482825', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=298
ROLE_INDEX=21
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

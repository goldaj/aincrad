"""E08010 — Noix et noisettes du marché ; invention non canonique, recette métier v4."""
from pathlib import Path
import sys, os
ICI=Path(__file__).resolve().parent
for folder in (ICI,ICI/'batch_shared'/'atelier-artisan',os.getenv('AINCRAD_BATCH_TRONC'),os.getenv('AINCRAD_BATCH_ARTISAN'),os.getenv('AINCRAD_RECETTES')):
    if folder:sys.path.insert(0,str(folder))
import artisan_v4 as v4
from math import sin,cos,pi

def _avec_noix(fn,*args):
    previous=v4.item
    def local_item(m,kind,i=0,mode=0):
        if kind!='nuts':return previous(m,kind,i,mode)
        a=v4.a;cc=(a.ACC,a.MAT,a.CL)[(i+mode)%3]
        v4.turned(m,[(0,.094),(.015,.13),(.055,.15),(.068,.14),(.068,.126),(.025,.10)],a.CL,a.GRÈS)
        # Eight unique angular positions; no duplicate j=8==j=0.
        for j in range(8):m.boule((cos(j*pi/4)*.078,.062,sin(j*pi/4)*.078),(.025,.027,.022),cc,a.BOIS,14,8)
    v4.item=local_item
    try:return fn(*args)
    finally:v4.item=previous

def construire_candidat(*args):return _avec_noix(v4.construire_candidat,*args)
def run(*args):return _avec_noix(v4.run,*args)
ROW={'origin': 'E08010', 'entrance_id': '108010', 'model': 'Rue5', 'bank': 'ville', 'role_hint': 'Fruit', 'roof': 'pots', 'status': 'a_faire', 'qa_status': 'non_commence', 'existing_key': '', 'existing_entrance_id': '', 'entry_source': '', 'plan_sha256': '', 'lane': '0', 'tile': '+19_+11', 'plan_x': '2075.400000000', 'plan_z': '3044.760000000', 'game_x': '4909.399902344', 'game_y': '0.312959999', 'game_z': '2826.760009766', 'angle_rad': '-2.671226405', 'sx': '0.877777775', 'sy': '0.995402396', 'sz': '0.863793118', 'threshold_x': '4911.404290619', 'threshold_z': '2822.817675171', 'outward_x': '0.453212791', 'outward_z': '-0.891402359', 'shell_width': '14.606222172', 'shell_depth': '8.845241526', 'ground_storey_height': '3.922880842', 'upper_storey_height': '3.095701451', 'storeys': '2', 'door_width': '1.630911106', 'door_height': '2.656728994', 'door_local_x': '0.000000000', 'door_local_z': '4.422620763', 'approach_status': 'aucun_appui_detecte', 'approach_blockers': ''}
ART_SEED=298
ROLE_INDEX=10
def construire(cle=None):return construire_candidat(ROW,ROLE_INDEX,ART_SEED)
if __name__=='__main__':run(ROW,ROLE_INDEX,ART_SEED)

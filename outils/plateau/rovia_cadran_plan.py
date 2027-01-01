"""La chambre du cadran, ses dégagements et les sondes du canal."""
from jour_carre import JourCarre

FUT=(1014.23,3.,-2853.26)
VIS=JourCarre(4.286,1.228,2.214,16,.146,4)
HAUT=round(FUT[1]+VIS.denivele,5)
PARVIS=(1063.13,3.,-2961.)
FOND=(1087.611,3.,-2851.76)
BAIES=((1003.73,3.,-2879.12,15.284,6.927,3,0),(1066.161,3.,-2879.218,11.154,5.706,4,1))


def axes():
    x,y,z=FUT
    def q(a,b):
        return round(x+a,5),HAUT,round(z+b,5)
    yield "cadran",[(1029.51,3.,-2853.2),(1026.791,3.,-2848.974),(1022.131,3.,-2848.974),
        *VIS.parcours(*FUT),q(-4.286,VIS.rayon),q(-4.286,-4.286),q(0.,-4.286),q(.0,-5.796)]


def poste():
    x,_,z=FUT
    return ("heures","Le cadran des passes",
            "La lune de laiton tourne au-dessus du canal. Quatre tours d’escalier longent le puits des contrepoids jusqu’au balcon qui domine la place.",
            (x,HAUT,z-5.796),(1040.22,-.394,-2920.11))


def palier(plan,batiment,lire,rampe):
    """Le plan suit les deux volées à chaque changement de sens."""
    n=len(plan["voies"])+list(plan["detours"]).index("cadran")
    x,_,z=FUT
    b=[x-6.61,z-6.61,x+6.61,z+6.61]
    liens=[]
    for i in range(VIS.tours*4):
        k=4+3*i
        liens.append(rampe(n,k,k+1,VIS.largeur))
    cotes=[liens[0][0]]+[v[1] for v in liens]
    noms=["Entrée"]+["Palier %d"%i for i in range(1,len(liens))]+["Balcon"]
    return batiment(lire,["tour_des_heures"],b,[(h,"Cadran   ·   "+nom) for h,nom in zip(cotes,noms,strict=True)],liens)

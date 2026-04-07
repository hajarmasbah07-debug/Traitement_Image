import matplotlib.pyplot as plt
from numpy import *
from random import randint, randrange


# Partie 1
# QST 1
def AfficherImg(img):
    plt.axis("off")
    plt.imshow(img, interpolation='nearest', cmap='gray')
    plt.show()


def ouvrirImage(chemin):
    """retourne la matrice de l'image"""
    img = plt.imread(chemin)  # plt.imread() retourne la matrice de l'image
    return img


def saveImage(img, name):
    """enregistrer un tableau ou une liste en une image (PNG par défaut)"""
    plt.imsave(f"{name}.png", img)



def image_noire(h, l):
    """générer une image noire á l'aide d'une matrice"""
    M = [[0]*h for i in range(l)]
    return M


# QST 5
def image_blanche(h, l):
    """générer une image blanche á l'aide d'une matrice"""
    mt = ones((h,l),dtype=float)
    return mt

# QST 6
def creerImgBlancNoir(h, l):
    N=image_noire(h,l)
    for i in range(len(N)):
        for j in range(len(N[0])):
            N[i][j]=(i+j)%2
    return N
# QST 7
def negatif(Img):
    # Assurez-vous que l'image est un tableau NumPy
    Img = array(Img)
    
    # Inverser les valeurs : 0 devient 1 et 1 devient 0
    Img = 1 - Img
    
    return Img

# QST 8
# print(image_noire(2,3))
# print(image_blanche(2,3))
# mt = creerImgBlancNoir(2,3)
# print(mt)
# print(negatif(mt))

# Partie 3: les images en niveau de gris
# QST 9
def luminance(Img):
    luminance= mean(Img)
    return luminance


# QST10
def contrast(Img):
    contrast=var(Img)
    return contrast
# QST 11
def profondeur(Img):
    # Check if Img is a file path or a numpy array
    if isinstance(Img, np.ndarray):
        M = Img  # If Img is already an array, use it directly
    else:
        M = plt.imread(Img)  # Otherwise, read the image from the file path

    max_value = M[0][0]  # Initialize the max value with the first pixel
    for i in range(len(M)):
        for j in range(len(M[i])):
            if M[i][j] > max_value:
                max_value = M[i][j]  # Update max value
    return max_value  # Return the max value after checking all pixels

                            
# QST 12
def ouvrir(img):
    """retourne la matrice d'une image"""
    imageA = plt.imread(img)
    return imageA
#Partie 4: Opérations élémentaires sur les images en mode gris
#QST 13
def inverser(img):
    L=[]
    for i in range (len(img)):
        L.append([])
        for j in img[i]:
            L[i].append(255-j)
    return L


#QST 14
def FlipH(img):
    L = []
    for i in range(len(img)):
        L.append([])
        for j in range(len(img[0])) :
            L[i].append(img[i][-j-1])
    return L

#QST 15
def poserV(img1,img2):
    imgV = [[0] * (len(img1[0])) for i in range(len(img1)+len(img2))]
    for i in range(len(img1)):
        for j in range(len(img1[0])):
            imgV[i][j]=img1[i][j]
    for i in range(len(img2)):
        for j in range(len(img2[0])):
            imgV[len(img1)+i][j]=img2[i][j]
    return imgV
#QST 16
def poserH(img1, img2):
    imgH = [[0] * (len(img1[0]) + len(img2[0])) for i in range(len(img1))]
    for i in range(len(img1)):
        for j in range(len(img1[0])):
            imgH[i][j] = img1[i][j]
        for j in range(len(img2[0])):
            imgH[i][len(img1[0]) + j] = img2[i][j]
    return imgH
#Partie 5: les images RGB
#QST 22
M=[[[210, 100, 255],[100, 50, 255],[90, 90, 255],[90, 90, 255],[90, 90, 255],[90, 80, 255]],
[[190, 255,89],[ 201, 255,29],[200, 255,100],[100, 255,90],[20, 255,200], [100, 255,80]],
[[255,0, 0],[ 255,0, 0],[255,0, 0],[255,0, 0],[255,0, 0], [255,0, 0]]]
# print(M[0][1][1]) #elle va afficher 50 (ligne 1,colonne 2,élément 2)
# print(M[1][0][1]) #elle va afficher 255 (ligne 2,colonne 1,élément 2)
# print(M[2][1][0]) #elle va afficher 255 (ligne 3,colonne 2,élément 1)

#QST 23
def memoire(img):
        """Retourne la valeur de la quantité de mémoire nécessaire pour stocker une image RGB."""
        quantite = len(img) * len(img[0]) * len(img[0][0]) * 3  # Chaque pixel est représenté par 3 octets
        return quantite

#QST 24

def initImageRGB():
    """
    Génère une image RGB de 400x600 pixels.
    Chaque pixel contient trois valeurs aléatoires entre 0 et 255 (R, G, B).
    
    Retourne:
        list: Une matrice 3D de 400x600x3 avec des valeurs RGB aléatoires.
    """
    imageRGB = [[[randint(0, 255), randint(0, 255), randint(0, 255)] for _ in range(600)] for _ in range(400)]
    return imageRGB

# Exemple d'utilisation
image = initImageRGB()
print(image[0][0])  # Affiche les valeurs RGB du premier pixel

#QST 25
def symetrieH(img):
    IMG = img.copy()
    rows, cols, channels = len(IMG), len(IMG[0]), len(IMG[0][0])

    for i in range(rows // 2):
        for j in range(cols):
            for z in range(channels):
                IMG[i][j][z], IMG[rows - i - 1][j][z] = IMG[rows - i - 1][j][z], IMG[i][j][z]

    return IMG
def symetrieV(img):
    L=[]
    for i in range(len(img)):
        L.append([])
        for j in range(len(img[0])):
            L[i].append(img[i][-j-1])
    return L

#QST 26
def grayscale(imageRGB):
    GS=imageRGB.copy()
    for i in range(len(GS)):
        for j in range(len(GS[0])):
            GS[i][j:j+1]=[(int(max(GS[i][j]))+int(min(GS[i][j])))//2]
    return GS


if __name__ == '__main__':
    print(" Ce programme traite les images.")
    # Demande du chemin de la fonction que l'on veut traiter.
    chem = input("Veuillez saisir le chemin de l'image:")
    chemin = r"{}".format(chem)

    # Ouvertur de l'image
    image = ouvrirImage(chemin)


    # Affichage des fonctions du programme et du numéro avec lequelle on peut leur faire appel.
    print(" Ce qui suit est la liste des fonctions qui existent dans ce programme.")
    print("Pour afficher l'image : 1")
    print("Pour sauvegarder l'image : 2")
    print("Pour afficher la luminance de l'image : 3")
    print("Pour afficher la luminance de l'image : 3")
    print("Pour afficher le contrast de l'image : 4")
    print("Pour afficher la profondeur de l'image : 5")
    print("Pour afficher la matrice associée à l'image : 6")
    print("Pour inverser les nuances de gris de l'image (Cette fonction peut agir seulement sur une image gris) : 7")
    print("Pour afficher l'image inverse horizontalement : 8")
    print("Pour interposer deux images verticalement : 9")
    print("Pour interposer deux images horizontealement : 10")
    print("Pour créer une imageRGB aléatoire : 11")
    print("Pour afficher l'image symétrique horizontalement : 12")
    print("Pour afficher l'image symétrique verticalement : 13")
    print("Pour afficher la valeur de lamemoire : 15")
    print("Pour  creer une image noire : 16")
    print("Pour creer une image blanche : 17")
    print("Pour creer une image blanche et noir: 18")
    print("Pour NEGATIVE : 19")
    print(
        "Pour transformer une image en couleur en image grise(Cette fonction agit seulement sur une image en couleur: 14")
    print("\n")

    # La boucle while est pour redemander le numéro de la fonction jusqu'à ce que l'utilisateur termine son travail.
    while True:
        # DEmande dy numéro de la fonction
        m = int(input("Saisissez le nombre associé à l'opération voulue :"))

        # Boucle if elif pour faire appel à la fonction selon son numéro
        if m == 1:
            
            AfficherImg(image)
        elif m == 2:
            nom=input(" saisir le nom du fichier")
            saveImage(image,nom)
        elif m == 3:
            resultat_luminance = luminance(image)
            print("La luminance de l'image :", resultat_luminance)
        elif m == 4:
            resultat_contrast = contrast(image)
            print("Le contrast de l'image :", resultat_contrast)
        elif m == 5:
            resultat_profondeur = profondeur(image)
            print("La valeur maximale dans l'image :", resultat_profondeur)
        elif m == 6:
            print(image)
        elif m == 7:
            image_inverse = inverser(image)
            AfficherImg(image_inverse)
        elif m == 8:
            image_flipe = FlipH(image)
            AfficherImg(image_flipe)
        elif m == 9:
            chem1 = input("Veuillez saisir le chemin de la deuxieme image:")
            chemin1 = r"{}".format(chem1)
            image1 = ouvrirImage(chemin1)
            posev = poserV(image, image1)
            AfficherImg(posev)
        elif m == 10:
            chem2 = input("Veuillez saisir le chemin de la deuxieme image:")
            chemin2 = r"{}".format(chem2)
            image2 = ouvrirImage(chemin2)
            poseH = poserH(image, image2)
            AfficherImg(poseH)
        elif m == 11:
            imageRGB = initImageRGB()
            AfficherImg(imageRGB)
        elif m == 12:
            AfficherImg(symetrieH(image))
        elif m == 13:
            AfficherImg(symetrieV(image))
        elif m == 14:
            AfficherImg(grayscale(image))
        elif m == 15:
            memoire(image) 
            print(memoire(image))
        elif m == 16:
            h=int(input("veuillez entrer h"))
            l=int(input("veuillez entrer l"))
            IMG=image_noire(h, l)
            AfficherImg(IMG)
        elif m == 17:
            h=int(input("veuillez entrer le nombre de lignes"))
            l=int(input("veuillez entrer le nombre de colonne"))
            IMG1=image_blanche(h, l) 
            AfficherImg(IMG1)
            plt.imshow(IMG1, cmap='gray', vmin=0, vmax=1)  # Colormap 'gray'
            plt.axis("off")  # Supprime les axes pour une meilleure visibilité
            plt.show()
        elif m == 18:
            h=int(input("veuillez entrer h"))
            l=int(input("veuillez entrer l"))
    
            AfficherImg(creerImgBlancNoir(h,l))
        elif m == 19:
            resultat_negatif = negatif(image)
            print("Image négative générée.")
            AfficherImg(resultat_negatif)

        else:
            print("Erreur! Veuillez réessasyer!")

        # Demander si l'utilisateur veut términer le taritement ou non.
        continuer = input("Voulez vous finir le programme?:")
        # Si l'utilisateur entre oui alors le programme va se términer, sinon on va redemander un autre numéro de fonction.
        if continuer != 'NON':
            break

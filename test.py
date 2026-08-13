
import matplotlib.pyplot as plt
import random


all_light_colors = [
     "whitesmoke", "gainsboro", "lightgray", "lightgrey", "silver",
    
    # Light Blues aur Cyans
    "aliceblue", "azure", "lightcyan", "powderblue", "paleturquoise", 
    "lightblue", "lightskyblue", "skyblue",
    
    # Light Greens
    "honeydew", "mintcream", "lightgreen", "palegreen",
    
    # Light Yellows, Beiges aur Oranges
    "ivory", "floralwhite", "oldlace", "linen", "seashell", 
    "antiquewhite", "papayawhip", "blanchedalmond", "bisque", 
    "moccasin", "navajowhite", "peachpuff", "khaki", "lightyellow",
    
    # Light Pinks, Reds aur Purples
    "lavender", "lavenderblush", "mistyrose", "pink", "lightpink", 
    "thistle", "plum"
]




x=[1,2,3,4,5,6,7,8,9,10]

y=[10,20,30,40,50,60,70,80,90,100]

colors=[]

nayanexp=[9000,6000,17000,5000,2000,5000,3000,12000]

month=['jan','fab','mar','apr','may','jun','jul','aug']

exp=[]
for i in nayanexp:
    if i==max(nayanexp):
        exp.append(0.1)
        colors.append("red")
    else:
        exp.append(0)
        colors.append(random.choice(all_light_colors))

# plt.scatter(x,y)
plt.pie(nayanexp,labels=month,autopct="%1.2f%%",colors=colors,explode=exp)
plt.savefig("expene.png")
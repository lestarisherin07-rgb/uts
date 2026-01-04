import math

def kubus(s):
    return 6*s*s, s**3

def balok(p, l, t):
    return 2*(p*l + p*t + l*t), p*l*t

def prisma_segitiga(a, t_segitiga, t_prisma):
    luas = (2 * (0.5 * a * t_segitiga)) + (a * t_prisma)
    volume = 0.5 * a * t_segitiga * t_prisma
    return luas, volume

def limas_segiempat(s, t):
    luas = s*s + 4*(0.5*s*t)
    volume = (1/3) * s*s * t
    return luas, volume

def tabung(r, t):
    luas = 2*math.pi*r*(r+t)
    volume = math.pi*r*r*t
    return luas, volume

def kerucut(r, t):
    s = math.sqrt(r*r + t*t)
    luas = math.pi*r*(r+s)
    volume = (1/3)*math.pi*r*r*t
    return luas, volume

def bola(r):
    return 4*math.pi*r*r, (4/3)*math.pi*r**3

def prisma_segiempat(p, l, t):
    return 2*(p*l + p*t + l*t), p*l*t

def limas_segitiga(a, t_alas, t_limas):
    luas = 0.5*a*t_alas + 3*(0.5*a*t_limas)
    volume = (1/3)*(0.5*a*t_alas)*t_limas
    return luas, volume

def kerucut_terpancung(r1, r2, t):
    s = math.sqrt((r1-r2)**2 + t**2)
    luas = math.pi*(r1+r2)*s + math.pi*(r1*r1 + r2*r2)
    volume = (1/3)*math.pi*t*(r1*r1 + r1*r2 + r2*r2)
    return luas, volume
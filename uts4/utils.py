import math

def persegi(s):
    return 4*s, s*s

def persegi_panjang(p, l):
    return 2*(p+l), p*l

def segitiga(a, t, s):
    return a+s+t, 0.5*a*t

def jajar_genjang(a, s, t):
    return 2*(a+s), a*t

def layang_layang(d1, d2, s1, s2):
    return 2*(s1+s2), 0.5*d1*d2

def belah_ketupat(d1, d2, s):
    return 4*s, 0.5*d1*d2

def trapesium(a, b, c, d, t):
    return a+b+c+d, 0.5*(a+b)*t

def lingkaran(r):
    return 2*math.pi*r, math.pi*r*r

def pentagon(s):
    k = 5*s
    l = (5*s*s)/(4*math.tan(math.pi/5))
    return k, l

def heksagon(s):
    return 6*s, (3*math.sqrt(3)*s*s)/2
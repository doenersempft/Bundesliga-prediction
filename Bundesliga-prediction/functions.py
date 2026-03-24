import numpy as np

CORRECTION = 8/45

def besthome(Bundesliga):
    best = 0
    for i in range(1, 18):
        if type(Bundesliga[i] != str):
            if (HForm(Bundesliga[i]) >= HForm(Bundesliga[best])):
                best = i
    return [Bundesliga[best], Bundesliga[best + 18], HForm(Bundesliga[best])]
def worsthome(Bundesliga):
    worst = 0
    for i in range(1, 18):
        if (HForm(Bundesliga[i]) < HForm(Bundesliga[worst])):
            worst = i
    return Bundesliga[worst + 18], HForm(Bundesliga[worst])
def bestaway(Bundesliga):
    best = 0
    for i in range(1, 18):
        if (AForm(Bundesliga[i]) >= AForm(Bundesliga[best])):
            best = i
    return Bundesliga[best + 18], AForm(Bundesliga[best])
def worstaway(Bundesliga):
    worst = 0
    for i in range(1, 18):
        if (AForm(Bundesliga[i]) < AForm(Bundesliga[worst])):
            worst = i
    return Bundesliga[worst + 18], AForm(Bundesliga[worst])
def HForm(Club):
    return ((0.5 * Club[0, 0] + 0.75 * Club[1, 0] + Club[2, 0]) * 1.5 + 0.5 * Club[0, 3] + 0.75 * Club[1, 3] + Club[2, 3]) * CORRECTION
def AForm(Club):
    return (0.5 * Club[0, 0] + 0.75 * Club[1, 0] + Club[2, 0] + (0.5 * Club[0, 3] + 0.75 * Club[1, 3] + Club[2, 3]) * 1.5) * CORRECTION
def HGoals(Club):
    return ((0.5 * Club[0, 1] + 0.75 * Club[1, 1] + Club[2, 1]) * 1.5 + 0.5 * Club[0, 4] + 0.75 * Club[1, 4] + Club[2, 4]) * CORRECTION
def AGoals(Club):
    return (0.5 * Club[0, 1] + 0.75 * Club[1, 1] + Club[2, 1] + (0.5 * Club[0, 4] + 0.75 * Club[1, 4] + Club[2, 4]) * 1.5) * CORRECTION
def HCons(Club):
    return ((0.5 * Club[0, 2] + 0.75 * Club[1, 2] + Club[2, 2]) * 1.5 + 0.5 * Club[0, 5] + 0.75 * Club[1, 5] + Club[2, 5]) * CORRECTION
def ACons(Club):
        return (0.5 * Club[0, 2] + 0.75 * Club[1, 2] + Club[2, 2] + (0.5 * Club[0, 5] + 0.75 * Club[1, 5] + Club[2, 5]) * 1.5) * CORRECTION
def Htiequote(Club):
    quote = 0
    factor = np.array([0.5, 0.75, 1])
    for i in range(3):
        if Club[i, 0] == 1.5:
            quote += 1 * factor[i]
    quote *= 1.5
    for i in range(3):
        if Club[i, 3] == 1.5:
            quote += 1 * factor[i]
    return quote * CORRECTION
def Atiequote(Club):
    quote = 0
    factor = np.array([0.5, 0.75, 1])
    for i in range(3):
        if Club[i, 3] == 1.5:
            quote += 1 * factor[i]
    quote *= 1.5
    for i in range(3):
        if Club[i, 0] == 1.5:
            quote += 1 * factor[i]
    return quote * CORRECTION
def predict(Home, Away):
    H = (HGoals(Home) + ACons(Away)) / 2.0
    A = (HCons(Home) + AGoals(Away)) / 2.0
    if (abs(HForm(Home) - AForm(Away)) < 0.1):
        if ((((Htiequote(Home) + Atiequote(Away)) / 2) > 0.5) or (round(A) > round(H))):
            H = (H + A) / 2
            A = H
        return [round(H), round(A)]
    elif (HForm(Home) > AForm(Away) and round(A) >= round(H)):
        while (round(A) >= round(H)):
            H += 1
            if (round(A) >= round(H) and A >= 0.5):
                A -= 1
    elif (HForm(Home) < AForm(Away) and round(A) <= round(H)):
        while (round(A) <= round(H)):
            A += 1
            if (round(A) <= round(H) and H >= 0.5):
                H -= 1
    return [round(H), round(A)]

def Hresult(Club, Goals, Cons):
    Club[0, 1] = Club[1, 1]
    Club[1, 1] = Club[2, 1]
    Club[2, 1] = Goals
    Club[0, 2] = Club[1, 2]
    Club[1, 2] = Club[2, 2]
    Club[2, 2] = Cons
    Club[0, 0] = Club[1, 0]
    Club[1, 0] = Club[2, 0]
    if Goals > Cons:
        Club[2, 0] = 3
    elif Goals < Cons:
        Club[2, 0] = 0
    else:
        Club[2, 0] = 1.5


def Aresult(Club, Cons, Goals):
    Club[0, 4] = Club[1, 4]
    Club[1, 4] = Club[2, 4]
    Club[2, 4] = Goals
    Club[0, 5] = Club[1, 5]
    Club[1, 5] = Club[2, 5]
    Club[2, 5] = Cons
    Club[0, 3] = Club[1, 3]
    Club[1, 3] = Club[2, 3]
    if Goals > Cons:
        Club[2, 3] = 3
    elif Goals < Cons:
        Club[2, 3] = 0
    else:
        Club[2, 3] = 1.5

def result(Home, Away, HG, AG):
    Hresult(Home, HG, AG)
    Aresult(Away, HG, AG)
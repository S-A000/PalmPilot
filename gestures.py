def is_open_palm(lm):
    tips = [8, 12, 16, 20]
    for tip in tips:
        if lm[tip].y > lm[tip - 2].y:
            return False
    return True

def is_fist(lm):
    tips = [8, 12, 16, 20]
    for tip in tips:
        if lm[tip].y < lm[tip - 2].y:
            return False
    return True

def is_pointing(lm):
    return (
        lm[8].y < lm[6].y and
        lm[12].y > lm[10].y and
        lm[16].y > lm[14].y and
        lm[20].y > lm[18].y
    )

def is_thumb_up(lm):
    return (
        lm[4].y < lm[3].y and
        lm[8].y > lm[6].y and
        lm[12].y > lm[10].y
    )

def is_victory(lm):
    return (
        lm[8].y < lm[6].y and
        lm[12].y < lm[10].y and
        lm[16].y > lm[14].y and
        lm[20].y > lm[18].y
    )

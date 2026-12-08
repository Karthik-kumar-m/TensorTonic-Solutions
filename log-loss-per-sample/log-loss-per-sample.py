import math

def log_loss(y_true, y_pred, eps=1e-15):
    losses = []
    for target, probability in zip(y_true, y_pred):
        clipped = max(eps, min(1 - eps, probability))
        losses.append(-(target * math.log(clipped) + (1 - target) * math.log(1 - clipped)))
    return losses
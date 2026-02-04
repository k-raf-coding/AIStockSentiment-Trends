from config import BUY_THRESHOLD, SELL_THRESHOLD, UNCERTAINTY_LIMIT

def generate_signal(pred_return, uncertainty):
    if uncertainty > UNCERTAINTY_LIMIT:
        return "HOLD"

    if pred_return > BUY_THRESHOLD:
        return "BUY"
    elif pred_return < SELL_THRESHOLD:
        return "SELL"
    else:
        return "HOLD"

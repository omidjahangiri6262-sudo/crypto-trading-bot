
class RiskManager:

    def __init__(
        self,
        risk_percent=1,
        max_open_positions=3
    ):
        self.risk_percent = risk_percent
        self.max_open_positions = max_open_positions

    def calculate_position(
        self,
        balance,
        entry_price,
        stop_loss,
        side
    ):
        if balance <= 0 or entry_price <= 0:
            return {
                "status": "error",
                "message": "Invalid balance or entry price"
            }

        side = side.upper()

        if side == "LONG" and stop_loss >= entry_price:
            return {
                "status": "error",
                "message": "LONG stop loss must be below entry"
            }

        if side == "SHORT" and stop_loss <= entry_price:
            return {
                "status": "error",
                "message": "SHORT stop loss must be above entry"
            }

        if side not in ("LONG", "SHORT"):
            return {
                "status": "error",
                "message": "Invalid trade direction"
            }

        risk_amount = balance * self.risk_percent / 100

        price_distance = abs(entry_price - stop_loss)

        quantity = risk_amount / price_distance

        position_value = quantity * entry_price

        return {
            "status": "success",
            "side": side,
            "entry_price": entry_price,
            "stop_loss": stop_loss,
            "risk_amount": round(risk_amount, 4),
            "quantity": round(quantity, 6),
            "position_value": round(position_value, 4),
            "risk_percent": self.risk_percent
        }


class SignalManager:
    def __init__(self, risk_reward_1=1.5, risk_reward_2=2.5):
        self.risk_reward_1 = risk_reward_1
        self.risk_reward_2 = risk_reward_2

    def create_signal(self, analysis):
        side = analysis.get("signal")
        entry = analysis.get("price")

        if side not in ("LONG", "SHORT") or not entry:
            return None

        entry = float(entry)
        ema20 = float(analysis.get("ema20", entry))

        # حد ضرر اولیه بر اساس EMA20
        if side == "LONG":
            stop_loss = min(ema20, entry * 0.99)
            if stop_loss >= entry:
                return None
            risk = entry - stop_loss
            take_profit_1 = entry + risk * self.risk_reward_1
            take_profit_2 = entry + risk * self.risk_reward_2

        else:
            stop_loss = max(ema20, entry * 1.01)
            if stop_loss <= entry:
                return None
            risk = stop_loss - entry
            take_profit_1 = entry - risk * self.risk_reward_1
            take_profit_2 = entry - risk * self.risk_reward_2

        return {
            "symbol": analysis.get("symbol", "UNKNOWN"),
            "direction": side,
            "entry": round(entry, 8),
            "stop_loss": round(stop_loss, 8),
            "take_profit_1": round(take_profit_1, 8),
            "take_profit_2": round(take_profit_2, 8),
            "risk_reward_1": self.risk_reward_1,
            "risk_reward_2": self.risk_reward_2,
            "rsi": analysis.get("rsi"),
            "status": "SIGNAL_ONLY"
        }

    

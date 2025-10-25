#prueba tecnica

class Stock:
    def __init__(self, symbol: str, current_price: float):
        self.symbol = symbol
        self.current_price = current_price

    def get_price(self):
        return self.current_price


class Portfolio:
    def __init__(self):
        self.stocks = {}       # {symbol: (cantidad, Stock)}
        self.allocation = {}   # {symbol: porcentaje objetivo}

    def add_stock(self, symbol: str, quantity: int, price: float):
        self.stocks[symbol] = (quantity, Stock(symbol, price))

    def set_allocation(self, allocation: dict):
        if abs(sum(allocation.values()) - 1.0) > 0.001:
            raise ValueError("Las proporciones deben sumar 1.0 (100%)")
        self.allocation = allocation

    def total_value(self):
        return sum(q * s.get_price() for q, s in self.stocks.values())

    def rebalance(self):
        total = self.total_value()
        result = {}

        for symbol, (quantity, stock) in self.stocks.items():
            current_value = quantity * stock.get_price()
            target_value = total * self.allocation.get(symbol, 0)
            diff = target_value - current_value

            if abs(diff) < 1e-6:
                action = "Hold"
            elif diff > 0:
                action = "Buy"
            else:
                action = "Sell"

            result[symbol] = {
                "action": action,
                "shares": round(abs(diff) / stock.get_price(), 2),
                "amount": round(abs(diff), 2)
            }

        return result


# Ejemplo de uso
if __name__ == "__main__":
    portfolio = Portfolio()
    portfolio.add_stock("META", 5, 300)
    portfolio.add_stock("AAPL", 3, 180)
    portfolio.set_allocation({"META": 0.4, "AAPL": 0.6})

    result = portfolio.rebalance()
    print("Portfolio Rebalance:")
    for sym, info in result.items():
        print(f"{sym}: {info['action']} {info['shares']} shares (${info['amount']})")

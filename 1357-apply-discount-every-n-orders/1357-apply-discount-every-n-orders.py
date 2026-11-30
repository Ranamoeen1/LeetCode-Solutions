class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.multiplier = (100 - discount) / 100.0
        # Product IDs are bounded by 200; index 0 is unused.
        self.price_table = [0] * 201
        for prod, price in zip(products, prices):
            self.price_table[prod] = price
        self.customer_count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customer_count += 1
        table = self.price_table
        subtotal = sum(table[prod] * qty for prod, qty in zip(product, amount))

        if self.customer_count % self.n == 0:
            return subtotal * self.multiplier
        return float(subtotal)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)




# class Cashier:
#     def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
#         self.n = n
#         self.discount = discount
#         self.price_map = {prod: price for prod, price in zip(products, prices)}
#         self.customer_count = 0

#     def getBill(self, product: list[int], amount: list[int]) -> float:
#         self.customer_count += 1
#         subtotal = sum(self.price_map[prod] * qty for prod, qty in zip(product, amount))

#         if self.customer_count % self.n == 0:
#             return subtotal * ((100 - self.discount) / 100)
#         return float(subtotal)


# # Your Cashier object will be instantiated and called as such:
# # obj = Cashier(n, discount, products, prices)
# # param_1 = obj.getBill(product,amount)
def final_price(amount: int) -> int:
    """Вернуть цену заказа в целых рублях с учётом скидки 5 % от 5000 рублей."""
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть положительной")
    if amount >= 5000:
        return amount * 95 // 100
    return amount

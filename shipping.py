"""온라인 서점의 배송비 계산입니다."""


def shipping_fee(order_total: int) -> int:
    """배송비를 계산합니다. 주문 금액이 5만 원 이상이면 0원, 아니면 3,000원입니다."""
    if order_total >= 50000:
        return 0
    return 3000


def payment_total(prices: list[int]) -> int:
    """결제 금액을 계산합니다. 책값의 합계에 배송비를 더합니다."""
    order_total = sum(prices)
    return order_total + shipping_fee(order_total)

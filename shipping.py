"""온라인 서점의 배송비 계산입니다."""

FREE_SHIPPING_TOTAL = 50000  # 무료 배송 기준 금액


def shipping_fee(order_total: int) -> int:
    """배송비를 계산합니다. 주문 금액이 5만 원 이상이면 0원, 아니면 3,000원입니다."""
    if order_total > FREE_SHIPPING_TOTAL:
        return 0
    return 3000
